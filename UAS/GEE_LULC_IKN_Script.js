// ============================================================
// PROJEK PENGINDERAAN JARAK JAUH
// Analisis Perubahan Tutupan Lahan (LULC) Kawasan IKN & PPU
// Kabupaten Penajam Paser Utara, Kalimantan Timur
// Periode: 2019 – 2024
// Platform: Google Earth Engine (GEE)
// Referensi: Brown et al. (2022) - Dynamic World
// DOI: https://doi.org/10.1038/s41597-022-01307-4
// ============================================================

// ============================================================
// BAGIAN 0: KONFIGURASI GLOBAL
// ============================================================

// Definisi AOI (Kawasan IKN & Kabupaten Penajam Paser Utara)
var AOI = ee.Geometry.Rectangle([116.35, -1.40, 117.10, -0.70]);

// Label kelas LULC (disesuaikan dengan taksonomi Dynamic World)
var CLASS_LABELS = [
  'Badan Air',       // 0
  'Hutan/Pohon',     // 1
  'Semak Belukar',   // 2
  'Vegetasi Basah',  // 3
  'Lahan Pertanian', // 4
  'Lahan Terbangun', // 5
  'Tanah Terbuka',   // 6
];

// Palet warna untuk visualisasi (urut sesuai CLASS_LABELS)
var CLASS_PALETTE = [
  '#419BDF', // Badan Air - biru
  '#397D49', // Hutan/Pohon - hijau tua
  '#88B053', // Semak Belukar - hijau muda
  '#7A87C6', // Vegetasi Basah - ungu
  '#E49635', // Lahan Pertanian - oranye
  '#C4281B', // Lahan Terbangun - merah
  '#A59B8F', // Tanah Terbuka - abu
];

// Tahun analisis (epoch)
var EPOCHS = [
  {year: 2019, start: '2019-04-01', end: '2019-10-31', label: 'T1_2019'},
  {year: 2021, start: '2021-04-01', end: '2021-10-31', label: 'T2_2021'},
  {year: 2024, start: '2024-04-01', end: '2024-10-31', label: 'T3_2024'},
];

// ============================================================
// BAGIAN 1: FUNGSI PRA-PENGOLAHAN CITRA
// ============================================================

// --- 1a. Cloud Masking Sentinel-2 (Surface Reflectance L2A) ---
function maskS2Clouds(image) {
  var scl = image.select('SCL'); // Scene Classification Layer
  // Mask: cloud shadow(3), cloud medium(8), cloud high(9), cirrus(10), snow(11)
  var cloudMask = scl.neq(3).and(scl.neq(8)).and(scl.neq(9))
                     .and(scl.neq(10)).and(scl.neq(11));
  // Mask tambahan menggunakan s2cloudless probability
  var qa = image.select('QA60');
  var cloudBitMask = 1 << 10;
  var cirrusBitMask = 1 << 11;
  var qaMask = qa.bitwiseAnd(cloudBitMask).eq(0)
                 .and(qa.bitwiseAnd(cirrusBitMask).eq(0));
  return image.updateMask(cloudMask.and(qaMask))
              .divide(10000)             // scale factor S2
              .copyProperties(image, ['system:time_start']);
}

// --- 1b. Cloud Masking Landsat 8/9 (Surface Reflectance) ---
function maskL8Clouds(image) {
  var qa = image.select('QA_PIXEL');
  // Bit 3: cloud shadow, Bit 4: snow, Bit 6: clear
  var clearBit = 1 << 6;
  var cloudBit = 1 << 3;
  var mask = qa.bitwiseAnd(clearBit).neq(0)
               .and(qa.bitwiseAnd(cloudBit).eq(0));
  return image.updateMask(mask)
              .multiply(0.0000275).add(-0.2) // scale factor L8/9
              .copyProperties(image, ['system:time_start']);
}

// --- 1c. Fungsi tambah band indeks spektral ke S2 ---
function addIndicesS2(image) {
  // NDVI: Normalized Difference Vegetation Index
  var ndvi = image.normalizedDifference(['B8', 'B4']).rename('NDVI');
  // NDWI: Normalized Difference Water Index (Gao)
  var ndwi = image.normalizedDifference(['B8', 'B11']).rename('NDWI');
  // NDBI: Normalized Difference Built-up Index
  var ndbi = image.normalizedDifference(['B11', 'B8']).rename('NDBI');
  // NBR: Normalized Burn Ratio
  var nbr = image.normalizedDifference(['B8', 'B12']).rename('NBR');
  // SAVI: Soil-Adjusted Vegetation Index
  var savi = image.expression(
    '1.5 * (NIR - RED) / (NIR + RED + 0.5)', {
      'NIR': image.select('B8'),
      'RED': image.select('B4')
    }).rename('SAVI');
  return image.addBands([ndvi, ndwi, ndbi, nbr, savi]);
}

// --- 1d. Fungsi tambah band indeks spektral ke L8/9 ---
function addIndicesL8(image) {
  var ndvi = image.normalizedDifference(['SR_B5', 'SR_B4']).rename('NDVI');
  var ndwi = image.normalizedDifference(['SR_B5', 'SR_B6']).rename('NDWI');
  var ndbi = image.normalizedDifference(['SR_B6', 'SR_B5']).rename('NDBI');
  var nbr  = image.normalizedDifference(['SR_B5', 'SR_B7']).rename('NBR');
  var savi = image.expression(
    '1.5 * (NIR - RED) / (NIR + RED + 0.5)', {
      'NIR': image.select('SR_B5'),
      'RED': image.select('SR_B4')
    }).rename('SAVI');
  return image.addBands([ndvi, ndwi, ndbi, nbr, savi]);
}

// ============================================================
// BAGIAN 2: MEMBANGUN KOMPOSIT CITRA PER EPOCH
// ============================================================

// Band Sentinel-2 yang digunakan sebagai fitur klasifikasi
var S2_BANDS = ['B2','B3','B4','B5','B6','B7','B8','B8A','B11','B12',
                'NDVI','NDWI','NDBI','NBR','SAVI'];
// Band Landsat 8/9 yang digunakan
var L8_BANDS = ['SR_B2','SR_B3','SR_B4','SR_B5','SR_B6','SR_B7',
                'NDVI','NDWI','NDBI','NBR','SAVI'];

// Fungsi membuat komposit median dari Sentinel-2
function makeS2Composite(startDate, endDate) {
  return ee.ImageCollection('COPERNICUS/S2_SR_HARMONIZED')
    .filterBounds(AOI)
    .filterDate(startDate, endDate)
    .filter(ee.Filter.lt('CLOUDY_PIXEL_PERCENTAGE', 20))
    .map(maskS2Clouds)
    .map(addIndicesS2)
    .select(S2_BANDS)
    .median()
    .clip(AOI);
}

// Fungsi membuat komposit median dari Landsat 8/9
function makeL8Composite(startDate, endDate) {
  // Gabung Landsat 8 + 9 (harmonized)
  var l8 = ee.ImageCollection('LANDSAT/LC08/C02/T1_L2')
    .filterBounds(AOI).filterDate(startDate, endDate).map(maskL8Clouds);
  var l9 = ee.ImageCollection('LANDSAT/LC09/C02/T1_L2')
    .filterBounds(AOI).filterDate(startDate, endDate).map(maskL8Clouds);
  return l8.merge(l9)
    .map(addIndicesL8)
    .select(L8_BANDS)
    .median()
    .clip(AOI);
}

// === Buat komposit untuk setiap epoch ===
print('=== Memproses komposit citra ===');

var composite_2019_s2 = makeS2Composite('2019-04-01', '2019-10-31');
var composite_2021_s2 = makeS2Composite('2021-04-01', '2021-10-31');
var composite_2024_s2 = makeS2Composite('2024-04-01', '2024-10-31');

var composite_2019_l8 = makeL8Composite('2019-04-01', '2019-10-31');
var composite_2021_l8 = makeL8Composite('2021-04-01', '2021-10-31');
var composite_2024_l8 = makeL8Composite('2024-04-01', '2024-10-31');

print('Komposit S2 2019 siap:', composite_2019_s2.bandNames());
print('Komposit S2 2024 siap:', composite_2024_s2.bandNames());

// ============================================================
// BAGIAN 3: VISUALISASI KOMPOSIT
// ============================================================

// Tambahkan ke peta
Map.centerObject(AOI, 10);
Map.addLayer(AOI, {color: 'FF0000'}, 'AOI Batas', false);

// Visualisasi RGB True Color S2
var rgbVis = {min: 0.0, max: 0.3, bands: ['B4', 'B3', 'B2']};
Map.addLayer(composite_2019_s2, rgbVis, 'S2 Komposit 2019 (RGB)');
Map.addLayer(composite_2024_s2, rgbVis, 'S2 Komposit 2024 (RGB)');

// Visualisasi False Color (NIR-Red-Green) untuk deteksi vegetasi
var falseColorVis = {min: 0.0, max: 0.5, bands: ['B8', 'B4', 'B3']};
Map.addLayer(composite_2024_s2, falseColorVis, 'S2 2024 False Color (NIR)', false);

// Visualisasi NDVI
var ndviVis = {min: -0.1, max: 0.8, palette: ['#d73027','#fee08b','#1a9850']};
Map.addLayer(composite_2019_s2.select('NDVI'), ndviVis, 'NDVI 2019', false);
Map.addLayer(composite_2024_s2.select('NDVI'), ndviVis, 'NDVI 2024', false);

// ============================================================
// BAGIAN 4: DYNAMIC WORLD V1 (Metode Jurnal Referensi)
// ============================================================

print('\n=== Bagian 4: Dynamic World V1 ===');

// Fungsi ambil modus kelas DW untuk periode tertentu
function getDynamicWorld(startDate, endDate) {
  var dw = ee.ImageCollection('GOOGLE/DYNAMICWORLD/V1')
    .filterBounds(AOI)
    .filterDate(startDate, endDate);
  // Mode = kelas yang paling sering muncul (agregasi temporal)
  var dwMode = dw.select('label').mode().clip(AOI);
  // Probabilitas rata-rata per kelas
  var dwProb = dw.select([
    'water','trees','grass','flooded_vegetation',
    'crops','shrub_and_scrub','built','bare','snow_and_ice'
  ]).mean().clip(AOI);
  return {mode: dwMode, prob: dwProb};
}

var dw2019 = getDynamicWorld('2019-04-01', '2019-10-31');
var dw2021 = getDynamicWorld('2021-04-01', '2021-10-31');
var dw2024 = getDynamicWorld('2024-04-01', '2024-10-31');

// Visualisasi Dynamic World (palet resmi dari dokumentasi GEE)
var DW_PALETTE = [
  '#419BDF', '#397D49', '#88B053', '#7A87C6',
  '#E49635', '#C4281B', '#A59B8F', '#DFC35A', '#B39FE1'
];
var dwVis = {min: 0, max: 8, palette: DW_PALETTE};

Map.addLayer(dw2019.mode, dwVis, 'Dynamic World 2019 (Mode)', false);
Map.addLayer(dw2024.mode, dwVis, 'Dynamic World 2024 (Mode)', false);

print('Dynamic World 2019 siap');
print('Dynamic World 2024 siap');

// ============================================================
// BAGIAN 5: REKLASIFIKASI DW → 7 KELAS LOKAL
// ============================================================
// Mapping DW (9 kelas) → Kelas Lokal (7 kelas):
// 0=water→0, 1=trees→1, 2=grass→2, 3=flooded_veg→3
// 4=crops→4, 5=shrub_and_scrub→2, 6=built→5, 7=bare→6, 8=snow→6

function reclassDW(dwLabel) {
  return dwLabel.remap(
    [0, 1, 2, 3, 4, 5, 6, 7, 8],
    [0, 1, 2, 3, 4, 2, 5, 6, 6]
  ).rename('class');
}

var dwClass_2019 = reclassDW(dw2019.mode);
var dwClass_2021 = reclassDW(dw2021.mode);
var dwClass_2024 = reclassDW(dw2024.mode);

var classVis = {min: 0, max: 6, palette: CLASS_PALETTE};
Map.addLayer(dwClass_2019, classVis, 'DW Reklasifikasi 2019', false);
Map.addLayer(dwClass_2024, classVis, 'DW Reklasifikasi 2024', false);

// ============================================================
// BAGIAN 6: KLASIFIKASI RANDOM FOREST LOKAL
// ============================================================
// CATATAN: Ganti koordinat titik training sesuai kondisi lapangan!
// Training samples ini adalah PLACEHOLDER - harus didigitasi manual
// berdasarkan inspeksi visual citra atau referensi lapangan.

print('\n=== Bagian 6: Random Forest Classifier ===');

// --- 6a. Training samples (EDIT KOORDINAT SESUAI LAPANGAN) ---
// Format: ee.Feature(ee.Geometry.Point([lon, lat]), {class: ID_KELAS})

var trainingPoints = ee.FeatureCollection([
  // === Kelas 0: Badan Air ===
  ee.Feature(ee.Geometry.Point([116.75, -1.05]), {class: 0}),
  ee.Feature(ee.Geometry.Point([116.80, -1.10]), {class: 0}),
  ee.Feature(ee.Geometry.Point([116.72, -1.15]), {class: 0}),
  ee.Feature(ee.Geometry.Point([116.85, -0.90]), {class: 0}),
  ee.Feature(ee.Geometry.Point([116.95, -1.20]), {class: 0}),

  // === Kelas 1: Hutan/Pohon ===
  ee.Feature(ee.Geometry.Point([116.55, -1.05]), {class: 1}),
  ee.Feature(ee.Geometry.Point([116.60, -1.15]), {class: 1}),
  ee.Feature(ee.Geometry.Point([116.50, -0.85]), {class: 1}),
  ee.Feature(ee.Geometry.Point([116.45, -1.20]), {class: 1}),
  ee.Feature(ee.Geometry.Point([116.58, -0.95]), {class: 1}),
  ee.Feature(ee.Geometry.Point([116.63, -1.30]), {class: 1}),
  ee.Feature(ee.Geometry.Point([116.42, -1.00]), {class: 1}),
  ee.Feature(ee.Geometry.Point([116.48, -1.35]), {class: 1}),

  // === Kelas 2: Semak Belukar ===
  ee.Feature(ee.Geometry.Point([116.65, -0.85]), {class: 2}),
  ee.Feature(ee.Geometry.Point([116.70, -1.25]), {class: 2}),
  ee.Feature(ee.Geometry.Point([116.55, -1.35]), {class: 2}),
  ee.Feature(ee.Geometry.Point([116.75, -0.75]), {class: 2}),
  ee.Feature(ee.Geometry.Point([116.68, -1.00]), {class: 2}),

  // === Kelas 3: Vegetasi Basah / Rawa ===
  ee.Feature(ee.Geometry.Point([116.78, -1.25]), {class: 3}),
  ee.Feature(ee.Geometry.Point([116.82, -1.30]), {class: 3}),
  ee.Feature(ee.Geometry.Point([116.76, -1.20]), {class: 3}),
  ee.Feature(ee.Geometry.Point([116.90, -1.15]), {class: 3}),

  // === Kelas 4: Lahan Pertanian ===
  ee.Feature(ee.Geometry.Point([116.88, -1.00]), {class: 4}),
  ee.Feature(ee.Geometry.Point([116.92, -1.05]), {class: 4}),
  ee.Feature(ee.Geometry.Point([116.85, -1.10]), {class: 4}),
  ee.Feature(ee.Geometry.Point([116.98, -0.90]), {class: 4}),
  ee.Feature(ee.Geometry.Point([117.00, -1.00]), {class: 4}),

  // === Kelas 5: Lahan Terbangun ===
  ee.Feature(ee.Geometry.Point([116.85, -1.20]), {class: 5}), // area IKN
  ee.Feature(ee.Geometry.Point([116.90, -1.25]), {class: 5}), // area IKN
  ee.Feature(ee.Geometry.Point([116.80, -1.30]), {class: 5}),
  ee.Feature(ee.Geometry.Point([116.95, -1.15]), {class: 5}),
  ee.Feature(ee.Geometry.Point([117.05, -1.05]), {class: 5}),
  ee.Feature(ee.Geometry.Point([117.00, -1.20]), {class: 5}),

  // === Kelas 6: Tanah Terbuka / Lahan Kosong ===
  ee.Feature(ee.Geometry.Point([116.87, -1.08]), {class: 6}),
  ee.Feature(ee.Geometry.Point([116.93, -1.12]), {class: 6}),
  ee.Feature(ee.Geometry.Point([116.75, -1.35]), {class: 6}),
  ee.Feature(ee.Geometry.Point([116.82, -1.38]), {class: 6}),
]);

// Tambahkan training points ke peta untuk verifikasi
Map.addLayer(trainingPoints, {color: 'yellow'}, 'Training Points', false);

// --- 6b. Sample nilai piksel dari komposit S2 pada titik training ---
var trainingFeatures = composite_2024_s2.sampleRegions({
  collection: trainingPoints,
  properties: ['class'],
  scale: 10,         // resolusi Sentinel-2
  tileScale: 4,
  geometries: true
});

print('Jumlah training samples:', trainingFeatures.size());

// --- 6c. Latih model Random Forest ---
var rfClassifier = ee.Classifier.smileRandomForest({
  numberOfTrees: 150,     // jumlah pohon keputusan
  variablesPerSplit: 5,   // fitur per split
  minLeafPopulation: 1,
  bagFraction: 0.5,
  seed: 42
}).train({
  features: trainingFeatures,
  classProperty: 'class',
  inputProperties: S2_BANDS
});

// --- 6d. Terapkan classifier ke seluruh komposit ---
var rfClass_2019 = composite_2019_s2.classify(rfClassifier).rename('class');
var rfClass_2021 = composite_2021_s2.classify(rfClassifier).rename('class');
var rfClass_2024 = composite_2024_s2.classify(rfClassifier).rename('class');

// Visualisasi hasil RF
Map.addLayer(rfClass_2019, classVis, 'RF Klasifikasi 2019', false);
Map.addLayer(rfClass_2021, classVis, 'RF Klasifikasi 2021', false);
Map.addLayer(rfClass_2024, classVis, 'RF Klasifikasi 2024');

print('Random Forest classifier berhasil dilatih!');
print('Feature importance:', rfClassifier.explain());

// ============================================================
// BAGIAN 7: VALIDASI AKURASI (CONFUSION MATRIX)
// ============================================================

print('\n=== Bagian 7: Uji Akurasi ===');

// --- 7a. Bagi training data: 70% train, 30% validasi ---
var withRandom = trainingFeatures.randomColumn('random', 42);
var trainSplit = withRandom.filter(ee.Filter.lt('random', 0.7));
var valSplit   = withRandom.filter(ee.Filter.gte('random', 0.7));

// Re-train dengan data latih saja
var rfFinal = ee.Classifier.smileRandomForest({
  numberOfTrees: 150,
  variablesPerSplit: 5,
  seed: 42
}).train({
  features: trainSplit,
  classProperty: 'class',
  inputProperties: S2_BANDS
});

// Klasifikasi ulang dan validasi
var validatedData = valSplit.classify(rfFinal, 'predicted');

// Hitung confusion matrix
var confMatrix = validatedData.errorMatrix('class', 'predicted');

print('=== HASIL UJI AKURASI ===');
print('Confusion Matrix:', confMatrix);
print('Overall Accuracy (OA):', confMatrix.accuracy());
print('Kappa Coefficient:', confMatrix.kappa());
print("Producer's Accuracy:", confMatrix.producersAccuracy());
print("Consumer's Accuracy:", confMatrix.consumersAccuracy());

// ============================================================
// BAGIAN 8: CHANGE DETECTION (Deteksi Perubahan)
// ============================================================

print('\n=== Bagian 8: Change Detection ===');

// --- 8a. Post-classification change: 2019 → 2024 ---
// Encode perubahan: fromClass * 10 + toClass (max: 69)
var changeMap = rfClass_2024.multiply(10).add(rfClass_2019).rename('change');

// Peta perubahan biner (apakah terjadi perubahan atau tidak?)
var changeMask = rfClass_2024.neq(rfClass_2019).rename('changed');

Map.addLayer(changeMask,
  {min: 0, max: 1, palette: ['#FFFFFF', '#FF0000']},
  'Area Berubah 2019→2024');

// --- 8b. Fokus: Deteksi deforestasi (Hutan → Non-Hutan) ---
var deforestation = rfClass_2019.eq(1).and(rfClass_2024.neq(1));
Map.addLayer(deforestation,
  {min: 0, max: 1, palette: ['#FFFFFF', '#8B0000']},
  'Deforestasi 2019→2024', false);

// --- 8c. Deteksi urbanisasi (Non-Terbangun → Terbangun) ---
var urbanization = rfClass_2019.neq(5).and(rfClass_2024.eq(5));
Map.addLayer(urbanization,
  {min: 0, max: 1, palette: ['#FFFFFF', '#FF4500']},
  'Urbanisasi 2019→2024', false);

// --- 8d. Hitung luasan per kelas LULC ---
function calcArea(classImage, label) {
  var areaImage = ee.Image.pixelArea().divide(10000); // dalam hektar
  var stats = areaImage.addBands(classImage).reduceRegion({
    reducer: ee.Reducer.sum().group({
      groupField: 1,
      groupName: 'class'
    }),
    geometry: AOI,
    scale: 10,
    maxPixels: 1e13,
    tileScale: 4
  });
  print('=== Luasan Kelas LULC (' + label + ') dalam Hektar ===', stats);
}

calcArea(rfClass_2019, '2019');
calcArea(rfClass_2021, '2021');
calcArea(rfClass_2024, '2024');

// ============================================================
// BAGIAN 9: EKSPOR HASIL KE GOOGLE DRIVE
// ============================================================

print('\n=== Bagian 9: Ekspor ke Google Drive ===');

// Fungsi ekspor generik
function exportToDrive(image, filename, description) {
  Export.image.toDrive({
    image: image.toInt16(),
    description: description,
    folder: 'PJJ_IKN_LULC',
    fileNamePrefix: filename,
    region: AOI,
    scale: 10,
    maxPixels: 1e13,
    crs: 'EPSG:4326',
    fileFormat: 'GeoTIFF'
  });
}

// Ekspor klasifikasi RF
exportToDrive(rfClass_2019, 'RF_LULC_IKN_2019', 'RF_LULC_IKN_2019');
exportToDrive(rfClass_2021, 'RF_LULC_IKN_2021', 'RF_LULC_IKN_2021');
exportToDrive(rfClass_2024, 'RF_LULC_IKN_2024', 'RF_LULC_IKN_2024');

// Ekspor Dynamic World
exportToDrive(dwClass_2019, 'DW_LULC_IKN_2019', 'DW_LULC_IKN_2019');
exportToDrive(dwClass_2024, 'DW_LULC_IKN_2024', 'DW_LULC_IKN_2024');

// Ekspor change detection
exportToDrive(changeMask.toUint8(), 'ChangeDetection_2019_2024',
              'ChangeDetection_IKN_2019_2024');
exportToDrive(deforestation.toUint8(), 'Deforestation_2019_2024',
              'Deforestation_IKN_2019_2024');
exportToDrive(urbanization.toUint8(), 'Urbanization_2019_2024',
              'Urbanization_IKN_2019_2024');

// Ekspor komposit S2 2024 (untuk referensi visual)
Export.image.toDrive({
  image: composite_2024_s2.select(['B4','B3','B2']).multiply(255).toUint8(),
  description: 'S2_Composite_RGB_2024',
  folder: 'PJJ_IKN_LULC',
  fileNamePrefix: 'S2_Composite_RGB_IKN_2024',
  region: AOI,
  scale: 10,
  maxPixels: 1e13,
  crs: 'EPSG:4326'
});

print('=== SEMUA TASK EKSPOR BERHASIL DIDAFTARKAN ===');
print('Cek tab "Tasks" di GEE untuk memulai ekspor!');

// ============================================================
// BAGIAN 10: LEGENDA DI PETA
// ============================================================

// Buat panel legenda
var legend = ui.Panel({
  style: {
    position: 'bottom-left',
    padding: '8px 15px',
    backgroundColor: 'white'
  }
});

var legendTitle = ui.Label({
  value: 'Legenda LULC',
  style: {fontWeight: 'bold', fontSize: '14px', margin: '0 0 6px 0'}
});
legend.add(legendTitle);

CLASS_LABELS.forEach(function(name, i) {
  var row = ui.Panel({layout: ui.Panel.Layout.Flow('horizontal')});
  var colorBox = ui.Label({
    style: {
      backgroundColor: CLASS_PALETTE[i],
      padding: '8px',
      margin: '0 6px 4px 0'
    }
  });
  var label = ui.Label({value: name, style: {margin: '0 0 4px 6px'}});
  row.add(colorBox);
  row.add(label);
  legend.add(row);
});

Map.add(legend);

// ============================================================
// RINGKASAN SCRIPT
// ============================================================
print('\n========================================');
print('SCRIPT LULC IKN - RINGKASAN');
print('========================================');
print('AOI: IKN & Kab. Penajam Paser Utara');
print('Periode: 2019 | 2021 | 2024');
print('Sensor: Sentinel-2 L2A + Landsat 8/9');
print('Metode 1: Dynamic World V1 (Deep Learning)');
print('Metode 2: Random Forest (150 pohon)');
print('Indeks: NDVI, NDWI, NDBI, NBR, SAVI');
print('Jumlah kelas: 7 kelas LULC');
print('Output: Peta LULC + Change Detection');
print('Referensi: Brown et al. (2022) - Nature Sci Data');
print('DOI: 10.1038/s41597-022-01307-4');
print('========================================');
