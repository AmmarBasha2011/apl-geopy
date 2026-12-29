Last updated: 2026-12-01

# مكتبة geopy للغة APL

الإحداثيات. كلمات عربية للغة APL تلف حزمة Python الحقيقية `geopy`.

## التثبيت

```
عمار مكتبة تحميل geopy
```

أو من داخل مشروعك:

```apl
استورد geopy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `geopy`، فلازم تكون متسطبة:

```
pip install geopy
```

## الكلمات اللي بتضيفها

**187 عنصراً عربياً** (الدوال: 161، الثوابت: 26).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جيوباي_ادابتيرس_URL_ليب_ادابتير` | `geopy.adapters.URLLibAdapter` | دالة |
| `جيوباي_ادابتيرس_URL_ليب_ادابتير_جلب_جسون` | `geopy.adapters.URLLibAdapter.get_json` | دالة |
| `جيوباي_ادابتيرس_URL_ليب_ادابتير_جلب_نص` | `geopy.adapters.URLLibAdapter.get_text` | دالة |
| `جيوباي_ادابتيرس_أساس_ادابتير` | `geopy.adapters.BaseAdapter` | دالة |
| `جيوباي_ادابتيرس_أساس_ادابتير_جلب_جسون` | `geopy.adapters.BaseAdapter.get_json` | دالة |
| `جيوباي_ادابتيرس_أساس_ادابتير_جلب_نص` | `geopy.adapters.BaseAdapter.get_text` | دالة |
| `جيوباي_ادابتيرس_أساس_اسينك_ادابتير` | `geopy.adapters.BaseAsyncAdapter` | دالة |
| `جيوباي_ادابتيرس_أساس_تزامن_ادابتير` | `geopy.adapters.BaseSyncAdapter` | دالة |
| `جيوباي_ادابتيرس_ادابتير_HTTP_خطأ` | `geopy.adapters.AdapterHTTPError` | دالة |
| `جيوباي_ادابتيرس_جلب_إعادة_محاولة_بعد` | `geopy.adapters.get_retry_after` | دالة |
| `جيوباي_ادابتيرس_ريكويستس_HTTP_ويث_SSL_كونتيكست_ادابتير` | `geopy.adapters.RequestsHTTPWithSSLContextAdapter` | دالة |
| `جيوباي_ادابتيرس_ريكويستس_HTTP_ويث_SSL_كونتيكست_ادابتير_بروكسي_ماناجير_فور` | `geopy.adapters.RequestsHTTPWithSSLContextAdapter.proxy_manager_for` | دالة |
| `جيوباي_ادابتيرس_ريكويستس_HTTP_ويث_SSL_كونتيكست_ادابتير_سيرت_فيريفي` | `geopy.adapters.RequestsHTTPWithSSLContextAdapter.cert_verify` | دالة |
| `جيوباي_ادابتيرس_ريكويستس_HTTP_ويث_SSL_كونتيكست_ادابتير_ينيت_بولماناجير` | `geopy.adapters.RequestsHTTPWithSSLContextAdapter.init_poolmanager` | دالة |
| `جيوباي_ادابتيرس_ريكويستس_ادابتير` | `geopy.adapters.RequestsAdapter` | دالة |
| `جيوباي_ادابتيرس_ريكويستس_ادابتير_جلب_جسون` | `geopy.adapters.RequestsAdapter.get_json` | دالة |
| `جيوباي_ادابتيرس_ريكويستس_ادابتير_جلب_نص` | `geopy.adapters.RequestsAdapter.get_text` | دالة |
| `جيوباي_ادابتيرس_يو_HTTP_ادابتير` | `geopy.adapters.AioHTTPAdapter` | دالة |
| `جيوباي_ادابتيرس_يو_HTTP_ادابتير_جلب_جسون` | `geopy.adapters.AioHTTPAdapter.get_json` | دالة |
| `جيوباي_ادابتيرس_يو_HTTP_ادابتير_جلب_نص` | `geopy.adapters.AioHTTPAdapter.get_text` | دالة |
| `جيوباي_بوينت_بوينت` | `geopy.point.Point` | دالة |
| `جيوباي_بوينت_بوينت_بارس_التيتود` | `geopy.point.Point.parse_altitude` | دالة |
| `جيوباي_بوينت_بوينت_بارس_ديجريس` | `geopy.point.Point.parse_degrees` | دالة |
| `جيوباي_بوينت_بوينت_فروم_بوينت` | `geopy.point.Point.from_point` | دالة |
| `جيوباي_بوينت_بوينت_فروم_تسلسل` | `geopy.point.Point.from_sequence` | دالة |
| `جيوباي_بوينت_بوينت_فروم_نص` | `geopy.point.Point.from_string` | دالة |
| `جيوباي_بوينت_بوينت_فورمات` | `geopy.point.Point.format` | دالة |
| `جيوباي_بوينت_بوينت_فورمات_التيتود` | `geopy.point.Point.format_altitude` | دالة |
| `جيوباي_بوينت_بوينت_فورمات_ديسيمال` | `geopy.point.Point.format_decimal` | دالة |
| `جيوباي_بوينت_بوينت_فورمات_ونيكود` | `geopy.point.Point.format_unicode` | دالة |
| `جيوباي_تيميزون_تيميزون` | `geopy.timezone.Timezone` | دالة |
| `جيوباي_تيميزون_فروم_تيميزون_اسم` | `geopy.timezone.from_timezone_name` | دالة |
| `جيوباي_تيميزون_فروم_ثابت_جمت_وفسيت` | `geopy.timezone.from_fixed_gmt_offset` | دالة |
| `جيوباي_تيميزون_ينسور_بيتز_هل_ينستاليد` | `geopy.timezone.ensure_pytz_is_installed` | دالة |
| `جيوباي_جيوكوديرس_أساس_جيوكودير` | `geopy.geocoders.base.Geocoder` | دالة |
| `جيوباي_جيوكوديرس_أساس_خيارات` | `geopy.geocoders.base.options` | دالة |
| `جيوباي_جيوكوديرس_اركجيس_ارك_GIS` | `geopy.geocoders.arcgis.ArcGIS` | دالة |
| `جيوباي_جيوكوديرس_اركجيس_ارك_GIS_اعكس` | `geopy.geocoders.arcgis.ArcGIS.reverse` | دالة |
| `جيوباي_جيوكوديرس_اركجيس_ارك_GIS_جيوكود` | `geopy.geocoders.arcgis.ArcGIS.geocode` | دالة |
| `جيوباي_جيوكوديرس_ازور_ازور_مابس` | `geopy.geocoders.azure.AzureMaps` | دالة |
| `جيوباي_جيوكوديرس_بانفرانك_BAN_فرانك` | `geopy.geocoders.banfrance.BANFrance` | دالة |
| `جيوباي_جيوكوديرس_بانفرانك_BAN_فرانك_اعكس` | `geopy.geocoders.banfrance.BANFrance.reverse` | دالة |
| `جيوباي_جيوكوديرس_بانفرانك_BAN_فرانك_جيوكود` | `geopy.geocoders.banfrance.BANFrance.geocode` | دالة |
| `جيوباي_جيوكوديرس_بيدو_بيدو` | `geopy.geocoders.baidu.Baidu` | دالة |
| `جيوباي_جيوكوديرس_بيدو_بيدو_V_3` | `geopy.geocoders.baidu.BaiduV3` | دالة |
| `جيوباي_جيوكوديرس_بيدو_بيدو_اعكس` | `geopy.geocoders.baidu.Baidu.reverse` | دالة |
| `جيوباي_جيوكوديرس_بيدو_بيدو_جيوكود` | `geopy.geocoders.baidu.Baidu.geocode` | دالة |
| `جيوباي_جيوكوديرس_بيكبوينت_بيك_بوينت` | `geopy.geocoders.pickpoint.PickPoint` | دالة |
| `جيوباي_جيوكوديرس_بيلياس_بيلياس` | `geopy.geocoders.pelias.Pelias` | دالة |
| `جيوباي_جيوكوديرس_بيلياس_بيلياس_اعكس` | `geopy.geocoders.pelias.Pelias.reverse` | دالة |
| `جيوباي_جيوكوديرس_بيلياس_بيلياس_جيوكود` | `geopy.geocoders.pelias.Pelias.geocode` | دالة |
| `جيوباي_جيوكوديرس_بينج_بينج` | `geopy.geocoders.bing.Bing` | دالة |
| `جيوباي_جيوكوديرس_بينج_بينج_اعكس` | `geopy.geocoders.bing.Bing.reverse` | دالة |
| `جيوباي_جيوكوديرس_بينج_بينج_جيوكود` | `geopy.geocoders.bing.Bing.geocode` | دالة |
| `جيوباي_جيوكوديرس_تومتوم_توم_توم` | `geopy.geocoders.tomtom.TomTom` | دالة |
| `جيوباي_جيوكوديرس_تومتوم_توم_توم_اعكس` | `geopy.geocoders.tomtom.TomTom.reverse` | دالة |
| `جيوباي_جيوكوديرس_تومتوم_توم_توم_جيوكود` | `geopy.geocoders.tomtom.TomTom.geocode` | دالة |
| `جيوباي_جيوكوديرس_جلب_جيوكودير_فور_سيرفيك` | `geopy.geocoders.get_geocoder_for_service` | دالة |
| `جيوباي_جيوكوديرس_جوجل_جوجل_V_3` | `geopy.geocoders.google.GoogleV3` | دالة |
| `جيوباي_جيوكوديرس_جوجل_جوجل_V_3_اعكس` | `geopy.geocoders.google.GoogleV3.reverse` | دالة |
| `جيوباي_جيوكوديرس_جوجل_جوجل_V_3_اعكس_تيميزون` | `geopy.geocoders.google.GoogleV3.reverse_timezone` | دالة |
| `جيوباي_جيوكوديرس_جوجل_جوجل_V_3_جيوكود` | `geopy.geocoders.google.GoogleV3.geocode` | دالة |
| `جيوباي_جيوكوديرس_جيوكوديارث_جيوكود_يرث` | `geopy.geocoders.geocodeearth.GeocodeEarth` | دالة |
| `جيوباي_جيوكوديرس_جيوكوديو_جيوكوديو` | `geopy.geocoders.geocodio.Geocodio` | دالة |
| `جيوباي_جيوكوديرس_جيوكوديو_جيوكوديو_اعكس` | `geopy.geocoders.geocodio.Geocodio.reverse` | دالة |
| `جيوباي_جيوكوديرس_جيوكوديو_جيوكوديو_جيوكود` | `geopy.geocoders.geocodio.Geocodio.geocode` | دالة |
| `جيوباي_جيوكوديرس_جيوكيو_جيوكيو` | `geopy.geocoders.geokeo.Geokeo` | دالة |
| `جيوباي_جيوكوديرس_جيوكيو_جيوكيو_اعكس` | `geopy.geocoders.geokeo.Geokeo.reverse` | دالة |
| `جيوباي_جيوكوديرس_جيوكيو_جيوكيو_جيوكود` | `geopy.geocoders.geokeo.Geokeo.geocode` | دالة |
| `جيوباي_جيوكوديرس_جيولاك_جيولاك` | `geopy.geocoders.geolake.Geolake` | دالة |
| `جيوباي_جيوكوديرس_جيولاك_جيولاك_جيوكود` | `geopy.geocoders.geolake.Geolake.geocode` | دالة |
| `جيوباي_جيوكوديرس_جيوناميس_جيو_ناميس` | `geopy.geocoders.geonames.GeoNames` | دالة |
| `جيوباي_جيوكوديرس_جيوناميس_جيو_ناميس_اعكس` | `geopy.geocoders.geonames.GeoNames.reverse` | دالة |
| `جيوباي_جيوكوديرس_جيوناميس_جيو_ناميس_اعكس_تيميزون` | `geopy.geocoders.geonames.GeoNames.reverse_timezone` | دالة |
| `جيوباي_جيوكوديرس_جيوناميس_جيو_ناميس_جيوكود` | `geopy.geocoders.geonames.GeoNames.geocode` | دالة |
| `جيوباي_جيوكوديرس_داتابك_بيانات_BC` | `geopy.geocoders.databc.DataBC` | دالة |
| `جيوباي_جيوكوديرس_داتابك_بيانات_BC_جيوكود` | `geopy.geocoders.databc.DataBC.geocode` | دالة |
| `جيوباي_جيوكوديرس_سمارتيستريتس_ليف_ادريس` | `geopy.geocoders.smartystreets.LiveAddress` | دالة |
| `جيوباي_جيوكوديرس_سمارتيستريتس_ليف_ادريس_جيوكود` | `geopy.geocoders.smartystreets.LiveAddress.geocode` | دالة |
| `جيوباي_جيوكوديرس_فوتون_فوتون` | `geopy.geocoders.photon.Photon` | دالة |
| `جيوباي_جيوكوديرس_فوتون_فوتون_اعكس` | `geopy.geocoders.photon.Photon.reverse` | دالة |
| `جيوباي_جيوكوديرس_فوتون_فوتون_جيوكود` | `geopy.geocoders.photon.Photon.geocode` | دالة |
| `جيوباي_جيوكوديرس_مابتيلير_طبّق_تيلير` | `geopy.geocoders.maptiler.MapTiler` | دالة |
| `جيوباي_جيوكوديرس_مابتيلير_طبّق_تيلير_اعكس` | `geopy.geocoders.maptiler.MapTiler.reverse` | دالة |
| `جيوباي_جيوكوديرس_مابتيلير_طبّق_تيلير_جيوكود` | `geopy.geocoders.maptiler.MapTiler.geocode` | دالة |
| `جيوباي_جيوكوديرس_مابكويست_طبّق_كويست` | `geopy.geocoders.mapquest.MapQuest` | دالة |
| `جيوباي_جيوكوديرس_مابكويست_طبّق_كويست_اعكس` | `geopy.geocoders.mapquest.MapQuest.reverse` | دالة |
| `جيوباي_جيوكوديرس_مابكويست_طبّق_كويست_جيوكود` | `geopy.geocoders.mapquest.MapQuest.geocode` | دالة |
| `جيوباي_جيوكوديرس_مابوكس_طبّق_بوكس` | `geopy.geocoders.mapbox.MapBox` | دالة |
| `جيوباي_جيوكوديرس_مابوكس_طبّق_بوكس_اعكس` | `geopy.geocoders.mapbox.MapBox.reverse` | دالة |
| `جيوباي_جيوكوديرس_مابوكس_طبّق_بوكس_جيوكود` | `geopy.geocoders.mapbox.MapBox.geocode` | دالة |
| `جيوباي_جيوكوديرس_نوميناتيم_نوميناتيم` | `geopy.geocoders.nominatim.Nominatim` | دالة |
| `جيوباي_جيوكوديرس_نوميناتيم_نوميناتيم_اعكس` | `geopy.geocoders.nominatim.Nominatim.reverse` | دالة |
| `جيوباي_جيوكوديرس_نوميناتيم_نوميناتيم_جيوكود` | `geopy.geocoders.nominatim.Nominatim.geocode` | دالة |
| `جيوباي_جيوكوديرس_هير_هير` | `geopy.geocoders.here.Here` | دالة |
| `جيوباي_جيوكوديرس_هير_هير_V_7` | `geopy.geocoders.here.HereV7` | دالة |
| `جيوباي_جيوكوديرس_هير_هير_V_7_اعكس` | `geopy.geocoders.here.HereV7.reverse` | دالة |
| `جيوباي_جيوكوديرس_هير_هير_V_7_جيوكود` | `geopy.geocoders.here.HereV7.geocode` | دالة |
| `جيوباي_جيوكوديرس_هير_هير_اعكس` | `geopy.geocoders.here.Here.reverse` | دالة |
| `جيوباي_جيوكوديرس_هير_هير_جيوكود` | `geopy.geocoders.here.Here.geocode` | دالة |
| `جيوباي_جيوكوديرس_وبينكاج_افتح_كاج` | `geopy.geocoders.opencage.OpenCage` | دالة |
| `جيوباي_جيوكوديرس_وبينكاج_افتح_كاج_اعكس` | `geopy.geocoders.opencage.OpenCage.reverse` | دالة |
| `جيوباي_جيوكوديرس_وبينكاج_افتح_كاج_جيوكود` | `geopy.geocoders.opencage.OpenCage.geocode` | دالة |
| `جيوباي_جيوكوديرس_وبينمابكويست_افتح_طبّق_كويست` | `geopy.geocoders.openmapquest.OpenMapQuest` | دالة |
| `جيوباي_جيوكوديرس_وسماب_وسماب` | `geopy.geocoders.woosmap.Woosmap` | دالة |
| `جيوباي_جيوكوديرس_وسماب_وسماب_اعكس` | `geopy.geocoders.woosmap.Woosmap.reverse` | دالة |
| `جيوباي_جيوكوديرس_وسماب_وسماب_جيوكود` | `geopy.geocoders.woosmap.Woosmap.geocode` | دالة |
| `جيوباي_جيوكوديرس_وهات_3_كلمات_وهات_3_كلمات` | `geopy.geocoders.what3words.What3Words` | دالة |
| `جيوباي_جيوكوديرس_وهات_3_كلمات_وهات_3_كلمات_V_3` | `geopy.geocoders.what3words.What3WordsV3` | دالة |
| `جيوباي_جيوكوديرس_وهات_3_كلمات_وهات_3_كلمات_V_3_اعكس` | `geopy.geocoders.what3words.What3WordsV3.reverse` | دالة |
| `جيوباي_جيوكوديرس_وهات_3_كلمات_وهات_3_كلمات_V_3_جيوكود` | `geopy.geocoders.what3words.What3WordsV3.geocode` | دالة |
| `جيوباي_جيوكوديرس_وهات_3_كلمات_وهات_3_كلمات_اعكس` | `geopy.geocoders.what3words.What3Words.reverse` | دالة |
| `جيوباي_جيوكوديرس_وهات_3_كلمات_وهات_3_كلمات_جيوكود` | `geopy.geocoders.what3words.What3Words.geocode` | دالة |
| `جيوباي_جيوكوديرس_يانديكس_يانديكس` | `geopy.geocoders.yandex.Yandex` | دالة |
| `جيوباي_جيوكوديرس_يانديكس_يانديكس_اعكس` | `geopy.geocoders.yandex.Yandex.reverse` | دالة |
| `جيوباي_جيوكوديرس_يانديكس_يانديكس_جيوكود` | `geopy.geocoders.yandex.Yandex.geocode` | دالة |
| `جيوباي_جيوكوديرس_يجنفرانك_IGN_فرانك` | `geopy.geocoders.ignfrance.IGNFrance` | دالة |
| `جيوباي_جيوكوديرس_يجنفرانك_IGN_فرانك_اعكس` | `geopy.geocoders.ignfrance.IGNFrance.reverse` | دالة |
| `جيوباي_جيوكوديرس_يجنفرانك_IGN_فرانك_جيوكود` | `geopy.geocoders.ignfrance.IGNFrance.geocode` | دالة |
| `جيوباي_ديستانك_جريت_سيركل` | `geopy.distance.great_circle` | دالة |
| `جيوباي_ديستانك_جريت_سيركل_ديستيناتيون` | `geopy.distance.great_circle.destination` | دالة |
| `جيوباي_ديستانك_جريت_سيركل_ميسور` | `geopy.distance.great_circle.measure` | دالة |
| `جيوباي_ديستانك_جيوديسيك` | `geopy.distance.geodesic` | دالة |
| `جيوباي_ديستانك_جيوديسيك_ديستيناتيون` | `geopy.distance.geodesic.destination` | دالة |
| `جيوباي_ديستانك_جيوديسيك_ضبط_يليبسويد` | `geopy.distance.geodesic.set_ellipsoid` | دالة |
| `جيوباي_ديستانك_جيوديسيك_ميسور` | `geopy.distance.geodesic.measure` | دالة |
| `جيوباي_ديستانك_ديستانك` | `geopy.distance.Distance` | دالة |
| `جيوباي_ديستانك_ديستانك_ديستيناتيون` | `geopy.distance.Distance.destination` | دالة |
| `جيوباي_ديستانك_ديستانك_ميسور` | `geopy.distance.Distance.measure` | دالة |
| `جيوباي_ديستانك_كمب` | `geopy.distance.cmp` | دالة |
| `جيوباي_ديستانك_لونلات` | `geopy.distance.lonlat` | دالة |
| `جيوباي_فورمات_فورمات_ديجريس` | `geopy.format.format_degrees` | دالة |
| `جيوباي_فورمات_فورمات_ديستانك` | `geopy.format.format_distance` | دالة |
| `جيوباي_لوكاتيون_لوكاتيون` | `geopy.location.Location` | دالة |
| `جيوباي_وتيل_اربط_صفّي` | `geopy.util.join_filter` | دالة |
| `جيوباي_وتيل_بيرويس` | `geopy.util.pairwise` | دالة |
| `جيوباي_وتيل_جلب_فيرسيون` | `geopy.util.get_version` | دالة |
| `جيوباي_ونيتس_اركسيكوندس` | `geopy.units.arcseconds` | دالة |
| `جيوباي_ونيتس_اركمينوتيس` | `geopy.units.arcminutes` | دالة |
| `جيوباي_ونيتس_ديجريس` | `geopy.units.degrees` | دالة |
| `جيوباي_ونيتس_راديانس` | `geopy.units.radians` | دالة |
| `جيوباي_ونيتس_فيت` | `geopy.units.feet` | دالة |
| `جيوباي_ونيتس_كيلوميتيرس` | `geopy.units.kilometers` | دالة |
| `جيوباي_ونيتس_ميتيرس` | `geopy.units.meters` | دالة |
| `جيوباي_ونيتس_ميليس` | `geopy.units.miles` | دالة |
| `جيوباي_ونيتس_ناوتيكال` | `geopy.units.nautical` | دالة |
| `جيوباي_يكسترا_معدل_ليميتير_أساس_معدل_ليميتير` | `geopy.extra.rate_limiter.BaseRateLimiter` | دالة |
| `جيوباي_يكسترا_معدل_ليميتير_اسينك_معدل_ليميتير` | `geopy.extra.rate_limiter.AsyncRateLimiter` | دالة |
| `جيوباي_يكسترا_معدل_ليميتير_معدل_ليميتير` | `geopy.extra.rate_limiter.RateLimiter` | دالة |
| `جيوباي_يكسك_جيوبي_خطأ` | `geopy.exc.GeopyError` | دالة |
| `جيوباي_يكسك_جيوكودير_اوثينتيكاتيون_فيلور` | `geopy.exc.GeocoderAuthenticationFailure` | دالة |
| `جيوباي_يكسك_جيوكودير_بارس_خطأ` | `geopy.exc.GeocoderParseError` | دالة |
| `جيوباي_يكسك_جيوكودير_تيميد_اوت` | `geopy.exc.GeocoderTimedOut` | دالة |
| `جيوباي_يكسك_جيوكودير_سيرفيك_خطأ` | `geopy.exc.GeocoderServiceError` | دالة |
| `جيوباي_يكسك_جيوكودير_كوتا_يكسيديد` | `geopy.exc.GeocoderQuotaExceeded` | دالة |
| `جيوباي_يكسك_جيوكودير_كويري_خطأ` | `geopy.exc.GeocoderQueryError` | دالة |
| `جيوباي_يكسك_جيوكودير_معدل_ليميتيد` | `geopy.exc.GeocoderRateLimited` | دالة |
| `جيوباي_يكسك_جيوكودير_نوت_فاوند` | `geopy.exc.GeocoderNotFound` | دالة |
| `جيوباي_يكسك_جيوكودير_ونافيلابل` | `geopy.exc.GeocoderUnavailable` | دالة |
| `جيوباي_يكسك_جيوكودير_ينسوفيسينت_بريفيليجيس` | `geopy.exc.GeocoderInsufficientPrivileges` | دالة |
| `جيوباي_يكسك_كونفيجوراتيون_خطأ` | `geopy.exc.ConfigurationError` | دالة |
| `جيوباي_بوينت_PRIME` | `geopy.point.PRIME` | ثابت |
| `جيوباي_بوينت_داوبل_PRIME` | `geopy.point.DOUBLE_PRIME` | ثابت |
| `جيوباي_بوينت_ديجري` | `geopy.point.DEGREE` | ثابت |
| `جيوباي_جيوكوديرس_اركجيس_افتراضي_WKID` | `geopy.geocoders.arcgis.DEFAULT_WKID` | ثابت |
| `جيوباي_ديستانك_EARTH_راديوس` | `geopy.distance.EARTH_RADIUS` | ثابت |
| `جيوباي_فورمات_ABBR_اركسيك` | `geopy.format.ABBR_ARCSEC` | ثابت |
| `جيوباي_فورمات_ABBR_اركمين` | `geopy.format.ABBR_ARCMIN` | ثابت |
| `جيوباي_فورمات_ABBR_ديجري` | `geopy.format.ABBR_DEGREE` | ثابت |
| `جيوباي_فورمات_ASCII_PRIME` | `geopy.format.ASCII_PRIME` | ثابت |
| `جيوباي_فورمات_ASCII_داوبل_PRIME` | `geopy.format.ASCII_DOUBLE_PRIME` | ثابت |
| `جيوباي_فورمات_ASCII_ديجري` | `geopy.format.ASCII_DEGREE` | ثابت |
| `جيوباي_فورمات_HTML_PRIME` | `geopy.format.HTML_PRIME` | ثابت |
| `جيوباي_فورمات_HTML_داوبل_PRIME` | `geopy.format.HTML_DOUBLE_PRIME` | ثابت |
| `جيوباي_فورمات_HTML_ديجري` | `geopy.format.HTML_DEGREE` | ثابت |
| `جيوباي_فورمات_PRIME` | `geopy.format.PRIME` | ثابت |
| `جيوباي_فورمات_XML_HEX_PRIME` | `geopy.format.XML_HEX_PRIME` | ثابت |
| `جيوباي_فورمات_XML_HEX_داوبل_PRIME` | `geopy.format.XML_HEX_DOUBLE_PRIME` | ثابت |
| `جيوباي_فورمات_XML_HEX_ديجري` | `geopy.format.XML_HEX_DEGREE` | ثابت |
| `جيوباي_فورمات_XML_ديسيمال_PRIME` | `geopy.format.XML_DECIMAL_PRIME` | ثابت |
| `جيوباي_فورمات_XML_ديسيمال_داوبل_PRIME` | `geopy.format.XML_DECIMAL_DOUBLE_PRIME` | ثابت |
| `جيوباي_فورمات_XML_ديسيمال_ديجري` | `geopy.format.XML_DECIMAL_DEGREE` | ثابت |
| `جيوباي_فورمات_داوبل_PRIME` | `geopy.format.DOUBLE_PRIME` | ثابت |
| `جيوباي_فورمات_ديجري` | `geopy.format.DEGREE` | ثابت |
| `جيوباي_فورمات_ديجريس_فورمات` | `geopy.format.DEGREES_FORMAT` | ثابت |
| `جيوباي_فورمات_ديستانك_فورمات` | `geopy.format.DISTANCE_FORMAT` | ثابت |
| `جيوباي_فورمات_لاتين1_ديجري` | `geopy.format.LATIN1_DEGREE` | ثابت |
