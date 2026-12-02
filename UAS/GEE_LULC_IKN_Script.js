// ============================================================================
// PROJEK UAS PENGINDERAAN JARAK JAUH
// Tema: Replikasi dan Pengembangan Alur Kerja Analisis Spasial Berbasis Citra Satelit
// Judul: Analisis Perubahan Tutupan Lahan (LULC) Kawasan IKN & Sepaku (Kab. PPU)
//        Periode 2019–2024 Menggunakan Dynamic World V1 dan Random Forest
// Platform: Google Earth Engine (JavaScript Code Editor)
// Referensi: Brown et al. (2022) - Dynamic World, Nature Scientific Data
//            DOI: https://doi.org/10.1038/s41597-022-01307-4
// ============================================================================

// ============================================================================
// BAGIAN 0: KONFIGURASI GLOBAL & WILAYAH KAJIAN (AOI)
// ============================================================================

// AOI terfokus pada Kawasan Inti IKN (Kecamatan Sepaku, Kab. Penajam Paser Utara)
// hingga pesisir utara Teluk Balikpapan & Sungai Mentawir (~39 km x 40 km).
var AOI = ee.Geometry.Rectangle([116.55, -1.18, 116.90, -0.82]);

// Skala penghitungan statistik luas di Console (20m agar cepat & bebas memory error;
// ekspor GeoTIFF pada Bagian 9 tetap menggunakan resolusi penuh 10m untuk Sentinel-2).
var STATS_SCALE = 20;

// Titik referensi geografis penting di dalam AOI
var TITIK_NOL_IKN = ee.Geometry.Point([116.708833, -0.973028]);
var BENDUNGAN_SEPAKU_SEMOI = ee.Geometry.Point([116.8402, -0.9093]);
var MENTAWIR = ee.Geometry.Point([116.770677, -1.021818]);

var ppuBoundary = ee.FeatureCollection('FAO/GAUL_SIMPLIFIED_500m/2015/level2')
  .filter(ee.Filter.eq('ADM2_NAME', 'Penajam Paser Utara'));

// 7 Kelas LULC lokal (diselaraskan dari 9 kelas Dynamic World)
var CLASS_LABELS = [
  'Badan Air',       // 0
  'Hutan/Pohon',     // 1
  'Semak Belukar',   // 2 (gabungan grass + shrub_and_scrub)
  'Vegetasi Basah',  // 3 (mangrove / rawa bervegetasi)
  'Lahan Pertanian', // 4
  'Lahan Terbangun', // 5
  'Tanah Terbuka'    // 6
];

var CLASS_PALETTE = [
  '#419BDF', // 0: Badan Air (biru)
  '#397D49', // 1: Hutan/Pohon (hijau tua)
  '#88B053', // 2: Semak Belukar (hijau muda)
  '#7A87C6', // 3: Vegetasi Basah (ungu kebiruan)
  '#E49635', // 4: Lahan Pertanian (oranye)
  '#C4281B', // 5: Lahan Terbangun (merah)
  '#A59B8F'  // 6: Tanah Terbuka (abu kecokelatan)
];

// Rentang waktu komposit musim kemarau (April–Oktober) per epoch
var EPOCH_DATES = {
  2019: {start: '2019-04-01', end: '2019-10-31'},
  2021: {start: '2021-04-01', end: '2021-10-31'},
  2024: {start: '2024-04-01', end: '2024-10-31'}
};

// ============================================================================
// BAGIAN 1: PRA-PENGOLAHAN CITRA & EKSTRAKSI INDEKS SPEKTRAL
// ============================================================================

var csPlus = ee.ImageCollection('GOOGLE/CLOUD_SCORE_PLUS/V1/S2_HARMONIZED');
var S2_OPTICAL = ['B2', 'B3', 'B4', 'B5', 'B6', 'B7', 'B8', 'B8A', 'B11', 'B12'];

// --- 1a. Cloud Masking & Scaling Sentinel-2 L2A (Cloud Score+ & SCL) ---
function preprocessS2(image) {
  // Ambang 0.50 agar tanah konstruksi terang tidak mudah terbuang sebagai awan
  var csMask = image.select('cs').gte(0.50);
  var scl = image.select('SCL');
  // Hindari 3 (cloud shadow), 8 (cloud medium), 9 (cloud high), 10 (cirrus)
  var sclMask = scl.neq(3).and(scl.neq(8)).and(scl.neq(9)).and(scl.neq(10));

  var optical = image.select(S2_OPTICAL).multiply(0.0001).toFloat();
  return optical.updateMask(csMask.and(sclMask))
                .copyProperties(image, ['system:time_start']);
}

// --- 1b. Cloud Masking & Scaling Landsat 8/9 Collection 2 Level-2 ---
var L8_OPTICAL = ['SR_B2', 'SR_B3', 'SR_B4', 'SR_B5', 'SR_B6', 'SR_B7'];

function preprocessL8(image) {
  var qa = image.select('QA_PIXEL');
  var mask = qa.bitwiseAnd(1 << 1).eq(0)
               .and(qa.bitwiseAnd(1 << 2).eq(0))
               .and(qa.bitwiseAnd(1 << 3).eq(0))
               .and(qa.bitwiseAnd(1 << 4).eq(0));

  var optical = image.select(L8_OPTICAL)
                     .multiply(0.0000275).add(-0.2)
                     .clamp(0, 1)
                     .toFloat();
  return optical.updateMask(mask)
                .copyProperties(image, ['system:time_start']);
}

// --- 1c. Penambahan 5 Indeks Spektral (dihitung pada komposit bersih) ---
function addIndicesS2(image) {
  var ndvi = image.normalizedDifference(['B8', 'B4']).rename('NDVI');
  var ndwi = image.normalizedDifference(['B3', 'B8']).rename('NDWI'); // McFeeters (badan air)
  var ndbi = image.normalizedDifference(['B11', 'B8']).rename('NDBI');
  var nbr  = image.normalizedDifference(['B8', 'B12']).rename('NBR');
  var savi = image.expression(
    '1.5 * (NIR - RED) / (NIR + RED + 0.5)', {
      'NIR': image.select('B8'),
      'RED': image.select('B4')
    }).rename('SAVI');
  return image.addBands([ndvi, ndwi, ndbi, nbr, savi]).toFloat();
}

function addIndicesL8(image) {
  var ndvi = image.normalizedDifference(['SR_B5', 'SR_B4']).rename('NDVI');
  var ndwi = image.normalizedDifference(['SR_B3', 'SR_B5']).rename('NDWI');
  var ndbi = image.normalizedDifference(['SR_B6', 'SR_B5']).rename('NDBI');
  var nbr  = image.normalizedDifference(['SR_B5', 'SR_B7']).rename('NBR');
  var savi = image.expression(
    '1.5 * (NIR - RED) / (NIR + RED + 0.5)', {
      'NIR': image.select('SR_B5'),
      'RED': image.select('SR_B4')
    }).rename('SAVI');
  return image.addBands([ndvi, ndwi, ndbi, nbr, savi]).toFloat();
}

// ============================================================================
// BAGIAN 2: MEMBANGUN KOMPOSIT BEBAS AWAN & PARAMETER CITRA
// ============================================================================

var S2_BANDS = S2_OPTICAL.concat(['NDVI', 'NDWI', 'NDBI', 'NBR', 'SAVI']);
var L8_BANDS = L8_OPTICAL.concat(['NDVI', 'NDWI', 'NDBI', 'NBR', 'SAVI']);

function buildS2Epoch(startDate, endDate) {
  // Filter awan < 35% sesuai ambang batas jurnal Dynamic World (Brown et al., 2022)
  var col = ee.ImageCollection('COPERNICUS/S2_SR_HARMONIZED')
    .filterBounds(AOI)
    .filterDate(startDate, endDate)
    .filter(ee.Filter.lt('CLOUDY_PIXEL_PERCENTAGE', 35))
    .linkCollection(csPlus, ['cs']);

  var medianOptical = col.map(preprocessS2).median().clip(AOI);
  var composite = addIndicesS2(medianOptical).select(S2_BANDS);
  return {collection: col, composite: composite};
}

function buildL8Epoch(startDate, endDate, includeL9) {
  var l8 = ee.ImageCollection('LANDSAT/LC08/C02/T1_L2')
    .filterBounds(AOI)
    .filterDate(startDate, endDate)
    .filter(ee.Filter.lt('CLOUD_COVER', 60));

  var col = l8;
  if (includeL9) {
    var l9 = ee.ImageCollection('LANDSAT/LC09/C02/T1_L2')
      .filterBounds(AOI)
      .filterDate(startDate, endDate)
      .filter(ee.Filter.lt('CLOUD_COVER', 60));
    col = l8.merge(l9);
  }

  var medianOptical = col.map(preprocessL8).median().clip(AOI);
  var composite = addIndicesL8(medianOptical).select(L8_BANDS);
  return {collection: col, composite: composite};
}

var s2_2019 = buildS2Epoch(EPOCH_DATES[2019].start, EPOCH_DATES[2019].end);
var s2_2021 = buildS2Epoch(EPOCH_DATES[2021].start, EPOCH_DATES[2021].end);
var s2_2024 = buildS2Epoch(EPOCH_DATES[2024].start, EPOCH_DATES[2024].end);

var l8_2019 = buildL8Epoch(EPOCH_DATES[2019].start, EPOCH_DATES[2019].end, false);
var l8_2021 = buildL8Epoch(EPOCH_DATES[2021].start, EPOCH_DATES[2021].end, false);
var l8_2024 = buildL8Epoch(EPOCH_DATES[2024].start, EPOCH_DATES[2024].end, true);

var composite_2019_s2 = s2_2019.composite;
var composite_2021_s2 = s2_2021.composite;
var composite_2024_s2 = s2_2024.composite;

var composite_2019_l8 = l8_2019.composite;
var composite_2021_l8 = l8_2021.composite;
var composite_2024_l8 = l8_2024.composite;

function getMeanIndices(composite) {
  return composite.select(['NDVI', 'NDWI', 'NDBI', 'NBR', 'SAVI']).reduceRegion({
    reducer: ee.Reducer.mean(),
    geometry: AOI,
    scale: 30,
    maxPixels: 1e13,
    tileScale: 8,
    bestEffort: true
  });
}

// ============================================================================
// BAGIAN 3: VISUALISASI KOMPOSIT & INDEKS SPEKTRAL
// ============================================================================

Map.centerObject(AOI, 11);
Map.addLayer(ppuBoundary, {color: '888888'}, 'Batas Kab. PPU (Referensi)', false);
Map.addLayer(
  ee.Image().byte().paint({featureCollection: ee.FeatureCollection([ee.Feature(AOI)]), color: 1, width: 2}),
  {palette: ['FF0000']},
  'Batas AOI IKN-Sepaku'
);

var rgbVisS2 = {min: 0.02, max: 0.28, bands: ['B4', 'B3', 'B2']};
var rgbVisL8 = {min: 0.02, max: 0.28, bands: ['SR_B4', 'SR_B3', 'SR_B2']};
var ndviVis  = {min: -0.1, max: 0.85, palette: ['#d73027', '#fee08b', '#1a9850']};
var ndbiVis  = {min: -0.4, max: 0.35, palette: ['#1a9850', '#ffffbf', '#d7191c']};
var ndwiVis  = {min: -0.6, max: 0.5,  palette: ['#8c510a', '#f5f5f5', '#01665e']};

Map.addLayer(composite_2019_s2, rgbVisS2, 'S2 Komposit RGB 2019', false);
Map.addLayer(composite_2024_s2, rgbVisS2, 'S2 Komposit RGB 2024', false);
Map.addLayer(composite_2024_l8, rgbVisL8, 'Landsat 8/9 Komposit RGB 2024', false);
Map.addLayer(composite_2019_s2.select('NDVI'), ndviVis, 'NDVI 2019', false);
Map.addLayer(composite_2024_s2.select('NDVI'), ndviVis, 'NDVI 2024', false);
Map.addLayer(composite_2024_s2.select('NDBI'), ndbiVis, 'NDBI 2024 (Terbangun)', false);
Map.addLayer(composite_2024_s2.select('NDWI'), ndwiVis, 'NDWI 2024 (Air)', false);

// ============================================================================
// BAGIAN 4: DYNAMIC WORLD V1 (REPLIKASI JURNAL BROWN ET AL., 2022)
// ============================================================================

function getDynamicWorld(startDate, endDate) {
  var dwCol = ee.ImageCollection('GOOGLE/DYNAMICWORLD/V1')
    .filterBounds(AOI)
    .filterDate(startDate, endDate);

  // Sesuai bagian "Uncertainties" Brown et al. (2022), label 8 (Snow & Ice)
  // kerap berasal dari awan residual; di Kalimantan Timur di-mask sebelum mode().
  var dwClean = dwCol.map(function(img) {
    return img.updateMask(img.select('label').neq(8));
  });

  var dwMode = dwClean.select('label').mode().clip(AOI);
  var dwReclass = dwMode.remap(
    [0, 1, 2, 3, 4, 5, 6, 7, 8],
    [0, 1, 2, 3, 4, 2, 5, 6, 6]
  ).rename('dw_class');

  return {count: dwCol.size(), mode: dwMode, reclass: dwReclass};
}

var dw2019 = getDynamicWorld(EPOCH_DATES[2019].start, EPOCH_DATES[2019].end);
var dw2021 = getDynamicWorld(EPOCH_DATES[2021].start, EPOCH_DATES[2021].end);
var dw2024 = getDynamicWorld(EPOCH_DATES[2024].start, EPOCH_DATES[2024].end);

var dwClass_2019 = dw2019.reclass;
var dwClass_2021 = dw2021.reclass;
var dwClass_2024 = dw2024.reclass;

var classVis = {min: 0, max: 6, palette: CLASS_PALETTE};
Map.addLayer(dwClass_2019, classVis, 'Dynamic World 2019 (7 Kelas)', false);
Map.addLayer(dwClass_2021, classVis, 'Dynamic World 2021 (7 Kelas)', false);
Map.addLayer(dwClass_2024, classVis, 'Dynamic World 2024 (7 Kelas)', false);

// ============================================================================
// BAGIAN 5: DATA SAMPEL LATIH & VALIDASI (SUPERVISED CLASSIFICATION)
// ============================================================================
// Pastikan seluruh titik/poligon sampel berada di DALAM kotak merah Batas AOI!
// Untuk menggunakan sampel buatan sendiri: ubah USE_CUSTOM_SAMPLES = true;
// ============================================================================

var USE_CUSTOM_SAMPLES = false;
var MAX_TRAIN_PER_CLASS = 80;
var MAX_VAL_PER_CLASS   = 50;

function tagClass(geomOrFc, classId) {
  var fc = (geomOrFc instanceof ee.Geometry)
    ? ee.FeatureCollection(geomOrFc.geometries().map(function(g) {
        return ee.Feature(ee.Geometry(g));
      }))
    : ee.FeatureCollection(geomOrFc);
  return fc.map(function(f) {
    return f.set('class', classId);
  });
}

var starterSamples = ee.FeatureCollection([
  // --- 0: Badan Air ---
  ee.Feature(ee.Geometry.Point([116.7550, -1.1600]), {class: 0}),
  ee.Feature(ee.Geometry.Point([116.7420, -1.1400]), {class: 0}),
  ee.Feature(ee.Geometry.Point([116.7320, -1.1200]), {class: 0}),
  ee.Feature(ee.Geometry.Point([116.7250, -1.1000]), {class: 0}),
  ee.Feature(ee.Geometry.Point([116.7350, -1.0800]), {class: 0}),
  ee.Feature(ee.Geometry.Point([116.7520, -1.0550]), {class: 0}),
  ee.Feature(ee.Geometry.Point([116.7680, -1.0320]), {class: 0}),
  ee.Feature(ee.Geometry.Point([116.8420, -0.9050]), {class: 0}),
  ee.Feature(ee.Geometry.Point([116.8480, -0.9000]), {class: 0}),
  ee.Feature(ee.Geometry.Point([116.7650, -1.1680]), {class: 0}),
  // --- 1: Hutan / Pohon ---
  ee.Feature(ee.Geometry.Point([116.5850, -0.9200]), {class: 1}),
  ee.Feature(ee.Geometry.Point([116.5950, -0.9600]), {class: 1}),
  ee.Feature(ee.Geometry.Point([116.6100, -1.0200]), {class: 1}),
  ee.Feature(ee.Geometry.Point([116.6200, -0.8700]), {class: 1}),
  ee.Feature(ee.Geometry.Point([116.6450, -0.8500]), {class: 1}),
  ee.Feature(ee.Geometry.Point([116.6600, -0.9000]), {class: 1}),
  ee.Feature(ee.Geometry.Point([116.5750, -1.0600]), {class: 1}),
  ee.Feature(ee.Geometry.Point([116.6050, -1.1100]), {class: 1}),
  ee.Feature(ee.Geometry.Point([116.8650, -0.8550]), {class: 1}),
  ee.Feature(ee.Geometry.Point([116.8800, -0.8800]), {class: 1}),
  // --- 2: Semak Belukar ---
  ee.Feature(ee.Geometry.Point([116.6550, -1.0350]), {class: 2}),
  ee.Feature(ee.Geometry.Point([116.6700, -1.0550]), {class: 2}),
  ee.Feature(ee.Geometry.Point([116.6950, -1.0450]), {class: 2}),
  ee.Feature(ee.Geometry.Point([116.7250, -0.9150]), {class: 2}),
  ee.Feature(ee.Geometry.Point([116.7450, -0.8850]), {class: 2}),
  ee.Feature(ee.Geometry.Point([116.7850, -0.8750]), {class: 2}),
  ee.Feature(ee.Geometry.Point([116.6300, -1.0850]), {class: 2}),
  ee.Feature(ee.Geometry.Point([116.6850, -1.1250]), {class: 2}),
  ee.Feature(ee.Geometry.Point([116.8200, -0.9950]), {class: 2}),
  ee.Feature(ee.Geometry.Point([116.8550, -1.0150]), {class: 2}),
  // --- 3: Vegetasi Basah / Mangrove ---
  ee.Feature(ee.Geometry.Point([116.7620, -1.0280]), {class: 3}),
  ee.Feature(ee.Geometry.Point([116.7750, -1.0350]), {class: 3}),
  ee.Feature(ee.Geometry.Point([116.7820, -1.0500]), {class: 3}),
  ee.Feature(ee.Geometry.Point([116.7480, -1.0720]), {class: 3}),
  ee.Feature(ee.Geometry.Point([116.7180, -1.0880]), {class: 3}),
  ee.Feature(ee.Geometry.Point([116.7120, -1.1120]), {class: 3}),
  ee.Feature(ee.Geometry.Point([116.7580, -1.1150]), {class: 3}),
  ee.Feature(ee.Geometry.Point([116.7720, -1.1320]), {class: 3}),
  ee.Feature(ee.Geometry.Point([116.7880, -1.1480]), {class: 3}),
  ee.Feature(ee.Geometry.Point([116.7220, -1.1450]), {class: 3}),
  // --- 4: Lahan Pertanian ---
  ee.Feature(ee.Geometry.Point([116.7850, -0.9350]), {class: 4}),
  ee.Feature(ee.Geometry.Point([116.8050, -0.9250]), {class: 4}),
  ee.Feature(ee.Geometry.Point([116.8180, -0.9150]), {class: 4}),
  ee.Feature(ee.Geometry.Point([116.8280, -0.9380]), {class: 4}),
  ee.Feature(ee.Geometry.Point([116.7980, -0.9550]), {class: 4}),
  ee.Feature(ee.Geometry.Point([116.8350, -0.9620]), {class: 4}),
  ee.Feature(ee.Geometry.Point([116.8620, -0.9450]), {class: 4}),
  ee.Feature(ee.Geometry.Point([116.7620, -0.9450]), {class: 4}),
  ee.Feature(ee.Geometry.Point([116.7420, -0.9650]), {class: 4}),
  ee.Feature(ee.Geometry.Point([116.8750, -0.9750]), {class: 4}),
  // --- 5: Lahan Terbangun ---
  ee.Feature(ee.Geometry.Point([116.7090, -0.9730]), {class: 5}),
  ee.Feature(ee.Geometry.Point([116.7120, -0.9680]), {class: 5}),
  ee.Feature(ee.Geometry.Point([116.7050, -0.9650]), {class: 5}),
  ee.Feature(ee.Geometry.Point([116.7160, -0.9780]), {class: 5}),
  ee.Feature(ee.Geometry.Point([116.7250, -0.9550]), {class: 5}),
  ee.Feature(ee.Geometry.Point([116.7620, -0.9220]), {class: 5}),
  ee.Feature(ee.Geometry.Point([116.8150, -0.9180]), {class: 5}),
  ee.Feature(ee.Geometry.Point([116.8350, -1.1480]), {class: 5}),
  ee.Feature(ee.Geometry.Point([116.8550, -1.1580]), {class: 5}),
  ee.Feature(ee.Geometry.Point([116.6850, -1.1550]), {class: 5}),
  // --- 6: Tanah Terbuka ---
  ee.Feature(ee.Geometry.Point([116.6980, -0.9780]), {class: 6}),
  ee.Feature(ee.Geometry.Point([116.7020, -0.9850]), {class: 6}),
  ee.Feature(ee.Geometry.Point([116.7180, -0.9620]), {class: 6}),
  ee.Feature(ee.Geometry.Point([116.7220, -0.9880]), {class: 6}),
  ee.Feature(ee.Geometry.Point([116.6900, -0.9650]), {class: 6}),
  ee.Feature(ee.Geometry.Point([116.7350, -0.9920]), {class: 6}),
  ee.Feature(ee.Geometry.Point([116.7480, -0.9820]), {class: 6}),
  ee.Feature(ee.Geometry.Point([116.6780, -0.9920]), {class: 6}),
  ee.Feature(ee.Geometry.Point([116.8280, -0.9020]), {class: 6}),
  ee.Feature(ee.Geometry.Point([116.8450, -1.1320]), {class: 6})
]);

var rawSamplesAll = starterSamples;
var sampleSourceMsg = 'PERHATIAN: Menggunakan starterSamples bawaan (70 titik).';
if (USE_CUSTOM_SAMPLES) {
  rawSamplesAll = tagClass(fc_air, 0)
    .merge(tagClass(fc_hutan, 1))
    .merge(tagClass(fc_semak, 2))
    .merge(tagClass(fc_basah, 3))
    .merge(tagClass(fc_pertanian, 4))
    .merge(tagClass(fc_terbangun, 5))
    .merge(tagClass(fc_terbuka, 6));
  sampleSourceMsg = 'Menggunakan CUSTOM Geometry Imports (maks. ' +
                    MAX_TRAIN_PER_CLASS + ' train + ' + MAX_VAL_PER_CLASS + ' val per kelas).';
}

// Pastikan hanya sampel di dalam AOI yang dipakai
var rawSamples = rawSamplesAll.filterBounds(AOI);
Map.addLayer(rawSamples, {color: 'FFFF00'}, 'Sampel Latih & Validasi', false);

function expandFeaturesToPoints(fc, classId, maxPts, seed) {
  var withArea = fc.map(function(f) {
    return f.set('_area', f.geometry(10).area(10));
  });
  var ptFc = withArea.filter(ee.Filter.lte('_area', 50))
                     .map(function(f) { return f.set('class', classId); });
  var polyFc = withArea.filter(ee.Filter.gt('_area', 50));

  var polyPts = polyFc.map(function(f) {
    return ee.FeatureCollection.randomPoints({
      region: f.geometry(10),
      points: 30,
      seed: seed,
      maxError: 10
    }).map(function(pt) { return pt.set('class', classId); });
  }).flatten();

  return ptFc.merge(polyPts).randomColumn('rnd2', seed).sort('rnd2').limit(maxPts);
}

var trainPtsAll = ee.FeatureCollection([]);
var valPtsAll   = ee.FeatureCollection([]);

for (var c = 0; c <= 6; c++) {
  var sub = rawSamples.filter(ee.Filter.eq('class', c));
  var nTotal = sub.size();
  var hasArea = sub.geometry(10).area(10).gt(500);

  var baseItems = ee.FeatureCollection(ee.Algorithms.If(
    nTotal.eq(1).and(hasArea),
    ee.FeatureCollection.randomPoints({
      region: sub.geometry(10),
      points: MAX_TRAIN_PER_CLASS + MAX_VAL_PER_CLASS,
      seed: 42 + c,
      maxError: 10
    }).map(function(f) { return f.set('class', c); }),
    sub
  ));

  var sortedItems = baseItems.randomColumn('rand', 100 + c).sort('rand');
  var mTotal = sortedItems.size();
  var mTrain = mTotal.multiply(0.7).round().min(mTotal.subtract(1)).max(1);

  var trainRaw = ee.FeatureCollection(ee.Algorithms.If(
    mTotal.gt(1),
    ee.FeatureCollection(sortedItems.toList(mTotal.max(1)).slice(0, mTrain)),
    sortedItems
  ));
  var valRaw = ee.FeatureCollection(ee.Algorithms.If(
    mTotal.gt(1),
    ee.FeatureCollection(sortedItems.toList(mTotal.max(1)).slice(mTrain)),
    ee.FeatureCollection([])
  ));

  var trainClsPts = expandFeaturesToPoints(trainRaw, c, MAX_TRAIN_PER_CLASS, 200 + c);
  var valClsPts   = expandFeaturesToPoints(valRaw, c, MAX_VAL_PER_CLASS, 300 + c);

  trainPtsAll = trainPtsAll.merge(trainClsPts);
  valPtsAll   = valPtsAll.merge(valClsPts);
}

// Ekstraksi nilai piksel komposit 2024
var trainFeaturesS2 = composite_2024_s2.sampleRegions({
  collection: trainPtsAll,
  properties: ['class'],
  scale: 10,
  tileScale: 8,
  geometries: true
}).filter(ee.Filter.notNull(S2_BANDS));

var valFeaturesS2 = composite_2024_s2.sampleRegions({
  collection: valPtsAll,
  properties: ['class'],
  scale: 10,
  tileScale: 8,
  geometries: true
}).filter(ee.Filter.notNull(S2_BANDS));

var trainFeaturesL8 = composite_2024_l8.sampleRegions({
  collection: trainPtsAll,
  properties: ['class'],
  scale: 30,
  tileScale: 8,
  geometries: true
}).filter(ee.Filter.notNull(L8_BANDS));

var valFeaturesL8 = composite_2024_l8.sampleRegions({
  collection: valPtsAll,
  properties: ['class'],
  scale: 30,
  tileScale: 8,
  geometries: true
}).filter(ee.Filter.notNull(L8_BANDS));

// ============================================================================
// BAGIAN 6: KLASIFIKASI SUPERVISED (RANDOM FOREST MULTI-SENSOR)
// ============================================================================

var rfS2 = ee.Classifier.smileRandomForest({
  numberOfTrees: 60,
  variablesPerSplit: 4,
  minLeafPopulation: 2,
  bagFraction: 0.632,
  seed: 42
}).train({
  features: trainFeaturesS2,
  classProperty: 'class',
  inputProperties: S2_BANDS
});

var rfClass_2019 = composite_2019_s2.classify(rfS2).rename('class');
var rfClass_2021 = composite_2021_s2.classify(rfS2).rename('class');
var rfClass_2024 = composite_2024_s2.classify(rfS2).rename('class');

var rfL8 = ee.Classifier.smileRandomForest({
  numberOfTrees: 60,
  variablesPerSplit: 3,
  minLeafPopulation: 2,
  bagFraction: 0.632,
  seed: 42
}).train({
  features: trainFeaturesL8,
  classProperty: 'class',
  inputProperties: L8_BANDS
});

var rfL8_2019 = composite_2019_l8.classify(rfL8).rename('class');
var rfL8_2021 = composite_2021_l8.classify(rfL8).rename('class');
var rfL8_2024 = composite_2024_l8.classify(rfL8).rename('class');

Map.addLayer(rfClass_2019, classVis, 'RF Sentinel-2 2019', false);
Map.addLayer(rfClass_2021, classVis, 'RF Sentinel-2 2021', false);
Map.addLayer(rfClass_2024, classVis, 'RF Sentinel-2 2024');
Map.addLayer(rfL8_2024, classVis, 'RF Landsat 8/9 2024 (30m)', false);

// ============================================================================
// BAGIAN 7: UJI AKURASI APPLE-TO-APPLE (RF S2 vs RF L8/9 vs DYNAMIC WORLD)
// ============================================================================

function formatAccuracyDict(errMatrix) {
  return ee.Dictionary({
    '1_Overall_Accuracy': errMatrix.accuracy(),
    '2_Kappa': errMatrix.kappa(),
    '3_Producers_Accuracy': errMatrix.producersAccuracy(),
    '4_Users_Accuracy': errMatrix.consumersAccuracy(),
    '5_Confusion_Matrix': errMatrix.array()
  });
}

var valPredS2 = valFeaturesS2.classify(rfS2, 'predicted');
var cmRfS2    = valPredS2.errorMatrix('class', 'predicted');

var valPredL8 = valFeaturesL8.classify(rfL8, 'predicted');
var cmRfL8    = valPredL8.errorMatrix('class', 'predicted');

var valDwS2 = dwClass_2024.sampleRegions({
  collection: valPtsAll,
  properties: ['class'],
  scale: 10,
  tileScale: 8,
  geometries: true
}).filter(ee.Filter.notNull(['dw_class']));
var cmDw = valDwS2.errorMatrix('class', 'dw_class');

var rfExplain = ee.Dictionary(rfS2.explain());

// ============================================================================
// BAGIAN 8: CHANGE DETECTION & STATISTIK LUASAN (2019 -> 2021 -> 2024)
// ============================================================================

function getClassAreaDict(classImage, scale) {
  var areaHa = ee.Image.pixelArea().divide(10000);
  var stats = areaHa.addBands(classImage.rename('class')).reduceRegion({
    reducer: ee.Reducer.sum().group({groupField: 1, groupName: 'class'}),
    geometry: AOI,
    scale: scale,
    maxPixels: 1e13,
    tileScale: 16,
    bestEffort: true
  });
  var groups = ee.List(stats.get('groups'));
  var keys = groups.map(function(item) {
    var cls = ee.Number(ee.Dictionary(item).get('class')).toInt().min(6).max(0);
    return ee.String(cls).cat('_').cat(ee.List(CLASS_LABELS).get(cls));
  });
  var vals = groups.map(function(item) {
    return ee.Number(ee.Dictionary(item).get('sum')).multiply(100).round().divide(100);
  });
  return ee.Dictionary.fromLists(keys, vals);
}

var rfArea2019 = getClassAreaDict(rfClass_2019, STATS_SCALE);
var rfArea2021 = getClassAreaDict(rfClass_2021, STATS_SCALE);
var rfArea2024 = getClassAreaDict(rfClass_2024, STATS_SCALE);

var dwArea2019 = getClassAreaDict(dwClass_2019, STATS_SCALE);
var dwArea2021 = getClassAreaDict(dwClass_2021, STATS_SCALE);
var dwArea2024 = getClassAreaDict(dwClass_2024, STATS_SCALE);

var l8Area2024 = getClassAreaDict(rfL8_2024, 30);

var changeMap     = rfClass_2019.multiply(10).add(rfClass_2024).rename('change');
var changeMask    = rfClass_2024.neq(rfClass_2019).rename('changed');
var deforestation = rfClass_2019.eq(1).and(rfClass_2024.neq(1)).rename('deforestation');
var urbanization  = rfClass_2019.neq(5).and(rfClass_2024.eq(5)).rename('urbanization');

Map.addLayer(changeMask.selfMask(), {palette: ['#FF0000']}, 'Area Berubah 2019->2024', false);
Map.addLayer(deforestation.selfMask(), {palette: ['#8B0000']}, 'Deforestasi 2019->2024', false);
Map.addLayer(urbanization.selfMask(), {palette: ['#FF6D00']}, 'Urbanisasi 2019->2024', false);

var areaHaImg = ee.Image.pixelArea().divide(10000);
var transStats = areaHaImg.addBands(changeMap).reduceRegion({
  reducer: ee.Reducer.sum().group({groupField: 1, groupName: 'code'}),
  geometry: AOI,
  scale: STATS_SCALE,
  maxPixels: 1e13,
  tileScale: 16,
  bestEffort: true
});
var transGroups = ee.List(transStats.get('groups'));

var transFc = ee.FeatureCollection(transGroups.map(function(item) {
  var d = ee.Dictionary(item);
  var code = ee.Number(d.get('code')).toInt();
  var fromCls = code.divide(10).floor().toInt().min(6).max(0);
  var toCls   = code.mod(10).toInt().min(6).max(0);
  var area    = ee.Number(d.get('sum')).multiply(100).round().divide(100);
  var label   = ee.String(ee.List(CLASS_LABELS).get(fromCls))
                  .cat(' -> ')
                  .cat(ee.List(CLASS_LABELS).get(toCls));
  return ee.Feature(null, {
    label: label,
    fromCls: fromCls,
    toCls: toCls,
    area_ha: area
  });
}));

var transDict = ee.Dictionary.fromLists(
  transFc.aggregate_array('label'),
  transFc.aggregate_array('area_ha')
);

var deforestAreaHa = ee.Number(
  transFc.filter(ee.Filter.eq('fromCls', 1)).filter(ee.Filter.neq('toCls', 1))
         .aggregate_sum('area_ha')
).multiply(100).round().divide(100);

var urbanAreaHa = ee.Number(
  transFc.filter(ee.Filter.neq('fromCls', 5)).filter(ee.Filter.eq('toCls', 5))
         .aggregate_sum('area_ha')
).multiply(100).round().divide(100);

var changedAreaHa = ee.Number(
  transFc.map(function(f) {
    return f.set('is_changed', ee.Number(f.get('fromCls')).neq(ee.Number(f.get('toCls'))));
  }).filter(ee.Filter.eq('is_changed', 1)).aggregate_sum('area_ha')
).multiply(100).round().divide(100);

var stableAreaHa = ee.Number(
  transFc.map(function(f) {
    return f.set('is_stable', ee.Number(f.get('fromCls')).eq(ee.Number(f.get('toCls'))));
  }).filter(ee.Filter.eq('is_stable', 1)).aggregate_sum('area_ha')
).multiply(100).round().divide(100);

// ============================================================================
// EKSEKUSI CONSOLE BERURUTAN (TIAP REQUEST KECIL AGAR BEBAS TIMEOUT / ERROR)
// ============================================================================

print('Memproses statistik secara bertahap (tunggu sampai STEP 5 selesai)...');
print(sampleSourceMsg);

var step1Obj = ee.Dictionary({
  AOI_km2: AOI.area(10).divide(1e6),
  AOI_hektar: AOI.area(10).divide(1e4),
  Jumlah_Scene: ee.Dictionary({
    S2_2019: s2_2019.collection.size(),
    S2_2021: s2_2021.collection.size(),
    S2_2024: s2_2024.collection.size(),
    L8_2019: l8_2019.collection.size(),
    L8_2021: l8_2021.collection.size(),
    L8_9_2024: l8_2024.collection.size(),
    DW_2019: dw2019.count,
    DW_2021: dw2021.count,
    DW_2024: dw2024.count
  }),
  Sampel_Total_Input: rawSamplesAll.aggregate_histogram('class'),
  Sampel_Dalam_AOI: rawSamples.aggregate_histogram('class'),
  Training_Terpakai_S2: trainFeaturesS2.aggregate_histogram('class'),
  Validasi_Terpakai_S2: valFeaturesS2.aggregate_histogram('class')
});

var step2Obj = ee.Dictionary({
  S2_2019: getMeanIndices(composite_2019_s2),
  S2_2021: getMeanIndices(composite_2021_s2),
  S2_2024: getMeanIndices(composite_2024_s2)
});

var step3AObj = ee.Dictionary({
  OOB_Error_RF_S2: rfExplain.get('outOfBagErrorEstimate'),
  Feature_Importance_RF_S2: rfExplain.get('importance'),
  Akurasi_RF_S2_10m: formatAccuracyDict(cmRfS2)
});

var step3BObj = ee.Dictionary({
  Akurasi_RF_L8_30m: formatAccuracyDict(cmRfL8),
  Akurasi_DynamicWorld_10m: formatAccuracyDict(cmDw)
});

var step4DObj = ee.Dictionary({
  Luas_DynamicWorld_ha: ee.Dictionary({'2019': dwArea2019, '2021': dwArea2021, '2024': dwArea2024}),
  Luas_RF_L8_2024_ha: l8Area2024
});

var step5Obj = ee.Dictionary({
  Ringkasan_Perubahan_Kritis_ha: ee.Dictionary({
    Deforestasi_Hutan_ke_NonHutan: deforestAreaHa,
    Urbanisasi_NonTerbangun_ke_Terbangun: urbanAreaHa,
    Total_Area_Berubah: changedAreaHa,
    Total_Area_Stabil: stableAreaHa
  }),
  Matriks_Transisi_2019_2024_ha: transDict
});

function runStep(label, eeObj, onDone) {
  eeObj.evaluate(function(res, err) {
    if (err) {
      print(label + ' [ERROR]:', err);
      if (onDone) onDone(null);
    } else {
      print(label + '\n' + JSON.stringify(res, null, 2));
      if (onDone) onDone(res);
    }
  });
}

// Jalankan berurutan 1 -> 2 -> 3A -> 3B -> 4A -> 4B -> 4C -> 4D -> 5
runStep('=== STEP 1: AOI, JUMLAH SCENE & SAMPEL ===', step1Obj, function() {
  runStep('=== STEP 2: RATA-RATA INDEKS SPEKTRAL ===', step2Obj, function() {
    runStep('=== STEP 3A: AKURASI & FEATURE IMPORTANCE RF SENTINEL-2 ===', step3AObj, function(res3a) {
      if (res3a && res3a.Feature_Importance_RF_S2) {
        var imp = res3a.Feature_Importance_RF_S2;
        var rows = Object.keys(imp).map(function(k) { return [k, imp[k]]; });
        rows.sort(function(a, b) { return b[1] - a[1]; });
        var impTable = [['Band / Indeks', 'Importance']].concat(rows);
        print(ui.Chart(impTable)
          .setChartType('ColumnChart')
          .setOptions({
            title: 'Feature Importance Random Forest (Sentinel-2 + Indeks Spektral)',
            hAxis: {title: 'Band / Indeks'},
            vAxis: {title: 'Importance Score'},
            legend: {position: 'none'},
            colors: ['#2E7D32']
          }));
      }

      runStep('=== STEP 3B: AKURASI RF LANDSAT & DYNAMIC WORLD ===', step3BObj, function() {
        runStep('=== STEP 4A: LUAS RF SENTINEL-2 2019 (HEKTAR) ===', rfArea2019, function(r19) {
          runStep('=== STEP 4B: LUAS RF SENTINEL-2 2021 (HEKTAR) ===', rfArea2021, function(r21) {
            runStep('=== STEP 4C: LUAS RF SENTINEL-2 2024 (HEKTAR) ===', rfArea2024, function(r24) {
              if (r19 && r21 && r24) {
                var areaTable = [['Kelas LULC', '2019', '2021', '2024']];
                for (var i = 0; i < CLASS_LABELS.length; i++) {
                  var key = i + '_' + CLASS_LABELS[i];
                  areaTable.push([
                    key,
                    r19[key] ? r19[key] : 0,
                    r21[key] ? r21[key] : 0,
                    r24[key] ? r24[key] : 0
                  ]);
                }
                print(ui.Chart(areaTable)
                  .setChartType('ColumnChart')
                  .setOptions({
                    title: 'Perubahan Luas Tutupan Lahan RF Sentinel-2 (2019 vs 2021 vs 2024)',
                    hAxis: {title: 'Kelas LULC'},
                    vAxis: {title: 'Luas (Hektar)'},
                    colors: ['#66BB6A', '#FFA726', '#EF5350']
                  }));
              }

              runStep('=== STEP 4D: LUAS DYNAMIC WORLD & LANDSAT (HEKTAR) ===', step4DObj, function() {
                runStep('=== STEP 5: CHANGE DETECTION & MATRIKS TRANSISI ===', step5Obj, null);
              });
            });
          });
        });
      });
    });
  });
});

// ============================================================================
// BAGIAN 9: EKSPOR HASIL PETA KE GOOGLE DRIVE (UNTUK LAYOUT QGIS / ARCGIS)
// ============================================================================

function exportRaster(image, name, scale) {
  Export.image.toDrive({
    image: image,
    description: name,
    folder: 'PJJ_IKN_LULC',
    fileNamePrefix: name,
    region: AOI,
    scale: scale,
    maxPixels: 1e13,
    crs: 'EPSG:4326',
    fileFormat: 'GeoTIFF'
  });
}

exportRaster(rfClass_2019.toUint8(), 'RF_S2_LULC_IKN_2019', 10);
exportRaster(rfClass_2021.toUint8(), 'RF_S2_LULC_IKN_2021', 10);
exportRaster(rfClass_2024.toUint8(), 'RF_S2_LULC_IKN_2024', 10);
exportRaster(rfL8_2024.toUint8(),    'RF_L8_LULC_IKN_2024', 30);
exportRaster(dwClass_2019.toUint8(), 'DW_LULC_IKN_2019', 10);
exportRaster(dwClass_2024.toUint8(), 'DW_LULC_IKN_2024', 10);

exportRaster(changeMap.toUint8(),     'ChangeMap_FromTo_2019_2024', 10);
exportRaster(deforestation.toUint8(), 'Deforestation_2019_2024', 10);
exportRaster(urbanization.toUint8(),  'Urbanization_2019_2024', 10);
exportRaster(composite_2019_s2.select('NDVI').toFloat(), 'S2_NDVI_IKN_2019', 10);
exportRaster(composite_2024_s2.select('NDVI').toFloat(), 'S2_NDVI_IKN_2024', 10);
exportRaster(composite_2024_s2.select('NDBI').toFloat(), 'S2_NDBI_IKN_2024', 10);

exportRaster(
  composite_2019_s2.select(['B4', 'B3', 'B2']).divide(0.3).clamp(0, 1).multiply(255).toUint8(),
  'S2_RGB_IKN_2019', 10
);
exportRaster(
  composite_2024_s2.select(['B4', 'B3', 'B2']).divide(0.3).clamp(0, 1).multiply(255).toUint8(),
  'S2_RGB_IKN_2024', 10
);

// ============================================================================
// BAGIAN 10: PENANDA LOKASI PENTING & LEGENDA PETA
// ============================================================================

var landmarks = ee.FeatureCollection([
  ee.Feature(TITIK_NOL_IKN, {name: 'Titik Nol IKN'}),
  ee.Feature(BENDUNGAN_SEPAKU_SEMOI, {name: 'Bendungan Sepaku Semoi'}),
  ee.Feature(MENTAWIR, {name: 'Desa/Sungai Mentawir'})
]);
Map.addLayer(landmarks, {color: '00FFFF'}, 'Titik Referensi IKN');

var legend = ui.Panel({
  style: {position: 'bottom-left', padding: '8px 14px', backgroundColor: 'white'}
});
legend.add(ui.Label({
  value: 'Legenda LULC IKN (7 Kelas)',
  style: {fontWeight: 'bold', fontSize: '13px', margin: '0 0 6px 0'}
}));

CLASS_LABELS.forEach(function(name, i) {
  var row = ui.Panel({layout: ui.Panel.Layout.Flow('horizontal')});
  row.add(ui.Label({
    style: {backgroundColor: CLASS_PALETTE[i], padding: '8px', margin: '0 6px 4px 0'}
  }));
  row.add(ui.Label({value: i + ' - ' + name, style: {fontSize: '12px', margin: '0 0 4px 2px'}}));
  legend.add(row);
});
Map.add(legend);
