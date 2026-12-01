"""مولّد تلقائياً — مكتبة geopy لـ APL.

الإحداثيات.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية geopy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GEOPY_FUNCS = {
    "جيوباي_ادابتيرس_URL_ليب_ادابتير": "geopy.adapters.URLLibAdapter",
    "جيوباي_ادابتيرس_URL_ليب_ادابتير_جلب_جسون": "geopy.adapters.URLLibAdapter.get_json",
    "جيوباي_ادابتيرس_URL_ليب_ادابتير_جلب_نص": "geopy.adapters.URLLibAdapter.get_text",
    "جيوباي_ادابتيرس_أساس_ادابتير": "geopy.adapters.BaseAdapter",
    "جيوباي_ادابتيرس_أساس_ادابتير_جلب_جسون": "geopy.adapters.BaseAdapter.get_json",
    "جيوباي_ادابتيرس_أساس_ادابتير_جلب_نص": "geopy.adapters.BaseAdapter.get_text",
    "جيوباي_ادابتيرس_أساس_اسينك_ادابتير": "geopy.adapters.BaseAsyncAdapter",
    "جيوباي_ادابتيرس_أساس_تزامن_ادابتير": "geopy.adapters.BaseSyncAdapter",
    "جيوباي_ادابتيرس_ادابتير_HTTP_خطأ": "geopy.adapters.AdapterHTTPError",
    "جيوباي_ادابتيرس_جلب_إعادة_محاولة_بعد": "geopy.adapters.get_retry_after",
    "جيوباي_ادابتيرس_ريكويستس_HTTP_ويث_SSL_كونتيكست_ادابتير": "geopy.adapters.RequestsHTTPWithSSLContextAdapter",
    "جيوباي_ادابتيرس_ريكويستس_HTTP_ويث_SSL_كونتيكست_ادابتير_بروكسي_ماناجير_فور": "geopy.adapters.RequestsHTTPWithSSLContextAdapter.proxy_manager_for",
    "جيوباي_ادابتيرس_ريكويستس_HTTP_ويث_SSL_كونتيكست_ادابتير_سيرت_فيريفي": "geopy.adapters.RequestsHTTPWithSSLContextAdapter.cert_verify",
    "جيوباي_ادابتيرس_ريكويستس_HTTP_ويث_SSL_كونتيكست_ادابتير_ينيت_بولماناجير": "geopy.adapters.RequestsHTTPWithSSLContextAdapter.init_poolmanager",
    "جيوباي_ادابتيرس_ريكويستس_ادابتير": "geopy.adapters.RequestsAdapter",
    "جيوباي_ادابتيرس_ريكويستس_ادابتير_جلب_جسون": "geopy.adapters.RequestsAdapter.get_json",
    "جيوباي_ادابتيرس_ريكويستس_ادابتير_جلب_نص": "geopy.adapters.RequestsAdapter.get_text",
    "جيوباي_ادابتيرس_يو_HTTP_ادابتير": "geopy.adapters.AioHTTPAdapter",
    "جيوباي_ادابتيرس_يو_HTTP_ادابتير_جلب_جسون": "geopy.adapters.AioHTTPAdapter.get_json",
    "جيوباي_ادابتيرس_يو_HTTP_ادابتير_جلب_نص": "geopy.adapters.AioHTTPAdapter.get_text",
    "جيوباي_بوينت_بوينت": "geopy.point.Point",
    "جيوباي_بوينت_بوينت_بارس_التيتود": "geopy.point.Point.parse_altitude",
    "جيوباي_بوينت_بوينت_بارس_ديجريس": "geopy.point.Point.parse_degrees",
    "جيوباي_بوينت_بوينت_فروم_بوينت": "geopy.point.Point.from_point",
    "جيوباي_بوينت_بوينت_فروم_تسلسل": "geopy.point.Point.from_sequence",
    "جيوباي_بوينت_بوينت_فروم_نص": "geopy.point.Point.from_string",
    "جيوباي_بوينت_بوينت_فورمات": "geopy.point.Point.format",
    "جيوباي_بوينت_بوينت_فورمات_التيتود": "geopy.point.Point.format_altitude",
    "جيوباي_بوينت_بوينت_فورمات_ديسيمال": "geopy.point.Point.format_decimal",
    "جيوباي_بوينت_بوينت_فورمات_ونيكود": "geopy.point.Point.format_unicode",
    "جيوباي_تيميزون_تيميزون": "geopy.timezone.Timezone",
    "جيوباي_تيميزون_فروم_تيميزون_اسم": "geopy.timezone.from_timezone_name",
    "جيوباي_تيميزون_فروم_ثابت_جمت_وفسيت": "geopy.timezone.from_fixed_gmt_offset",
    "جيوباي_تيميزون_ينسور_بيتز_هل_ينستاليد": "geopy.timezone.ensure_pytz_is_installed",
    "جيوباي_جيوكوديرس_أساس_جيوكودير": "geopy.geocoders.base.Geocoder",
    "جيوباي_جيوكوديرس_أساس_خيارات": "geopy.geocoders.base.options",
    "جيوباي_جيوكوديرس_اركجيس_ارك_GIS": "geopy.geocoders.arcgis.ArcGIS",
    "جيوباي_جيوكوديرس_اركجيس_ارك_GIS_اعكس": "geopy.geocoders.arcgis.ArcGIS.reverse",
    "جيوباي_جيوكوديرس_اركجيس_ارك_GIS_جيوكود": "geopy.geocoders.arcgis.ArcGIS.geocode",
    "جيوباي_جيوكوديرس_ازور_ازور_مابس": "geopy.geocoders.azure.AzureMaps",
    "جيوباي_جيوكوديرس_بانفرانك_BAN_فرانك": "geopy.geocoders.banfrance.BANFrance",
    "جيوباي_جيوكوديرس_بانفرانك_BAN_فرانك_اعكس": "geopy.geocoders.banfrance.BANFrance.reverse",
    "جيوباي_جيوكوديرس_بانفرانك_BAN_فرانك_جيوكود": "geopy.geocoders.banfrance.BANFrance.geocode",
    "جيوباي_جيوكوديرس_بيدو_بيدو": "geopy.geocoders.baidu.Baidu",
    "جيوباي_جيوكوديرس_بيدو_بيدو_V_3": "geopy.geocoders.baidu.BaiduV3",
    "جيوباي_جيوكوديرس_بيدو_بيدو_اعكس": "geopy.geocoders.baidu.Baidu.reverse",
    "جيوباي_جيوكوديرس_بيدو_بيدو_جيوكود": "geopy.geocoders.baidu.Baidu.geocode",
    "جيوباي_جيوكوديرس_بيكبوينت_بيك_بوينت": "geopy.geocoders.pickpoint.PickPoint",
    "جيوباي_جيوكوديرس_بيلياس_بيلياس": "geopy.geocoders.pelias.Pelias",
    "جيوباي_جيوكوديرس_بيلياس_بيلياس_اعكس": "geopy.geocoders.pelias.Pelias.reverse",
    "جيوباي_جيوكوديرس_بيلياس_بيلياس_جيوكود": "geopy.geocoders.pelias.Pelias.geocode",
    "جيوباي_جيوكوديرس_بينج_بينج": "geopy.geocoders.bing.Bing",
    "جيوباي_جيوكوديرس_بينج_بينج_اعكس": "geopy.geocoders.bing.Bing.reverse",
    "جيوباي_جيوكوديرس_بينج_بينج_جيوكود": "geopy.geocoders.bing.Bing.geocode",
    "جيوباي_جيوكوديرس_تومتوم_توم_توم": "geopy.geocoders.tomtom.TomTom",
    "جيوباي_جيوكوديرس_تومتوم_توم_توم_اعكس": "geopy.geocoders.tomtom.TomTom.reverse",
    "جيوباي_جيوكوديرس_تومتوم_توم_توم_جيوكود": "geopy.geocoders.tomtom.TomTom.geocode",
    "جيوباي_جيوكوديرس_جلب_جيوكودير_فور_سيرفيك": "geopy.geocoders.get_geocoder_for_service",
    "جيوباي_جيوكوديرس_جوجل_جوجل_V_3": "geopy.geocoders.google.GoogleV3",
    "جيوباي_جيوكوديرس_جوجل_جوجل_V_3_اعكس": "geopy.geocoders.google.GoogleV3.reverse",
    "جيوباي_جيوكوديرس_جوجل_جوجل_V_3_اعكس_تيميزون": "geopy.geocoders.google.GoogleV3.reverse_timezone",
    "جيوباي_جيوكوديرس_جوجل_جوجل_V_3_جيوكود": "geopy.geocoders.google.GoogleV3.geocode",
    "جيوباي_جيوكوديرس_جيوكوديارث_جيوكود_يرث": "geopy.geocoders.geocodeearth.GeocodeEarth",
    "جيوباي_جيوكوديرس_جيوكوديو_جيوكوديو": "geopy.geocoders.geocodio.Geocodio",
    "جيوباي_جيوكوديرس_جيوكوديو_جيوكوديو_اعكس": "geopy.geocoders.geocodio.Geocodio.reverse",
    "جيوباي_جيوكوديرس_جيوكوديو_جيوكوديو_جيوكود": "geopy.geocoders.geocodio.Geocodio.geocode",
    "جيوباي_جيوكوديرس_جيوكيو_جيوكيو": "geopy.geocoders.geokeo.Geokeo",
    "جيوباي_جيوكوديرس_جيوكيو_جيوكيو_اعكس": "geopy.geocoders.geokeo.Geokeo.reverse",
    "جيوباي_جيوكوديرس_جيوكيو_جيوكيو_جيوكود": "geopy.geocoders.geokeo.Geokeo.geocode",
    "جيوباي_جيوكوديرس_جيولاك_جيولاك": "geopy.geocoders.geolake.Geolake",
    "جيوباي_جيوكوديرس_جيولاك_جيولاك_جيوكود": "geopy.geocoders.geolake.Geolake.geocode",
    "جيوباي_جيوكوديرس_جيوناميس_جيو_ناميس": "geopy.geocoders.geonames.GeoNames",
    "جيوباي_جيوكوديرس_جيوناميس_جيو_ناميس_اعكس": "geopy.geocoders.geonames.GeoNames.reverse",
    "جيوباي_جيوكوديرس_جيوناميس_جيو_ناميس_اعكس_تيميزون": "geopy.geocoders.geonames.GeoNames.reverse_timezone",
    "جيوباي_جيوكوديرس_جيوناميس_جيو_ناميس_جيوكود": "geopy.geocoders.geonames.GeoNames.geocode",
    "جيوباي_جيوكوديرس_داتابك_بيانات_BC": "geopy.geocoders.databc.DataBC",
    "جيوباي_جيوكوديرس_داتابك_بيانات_BC_جيوكود": "geopy.geocoders.databc.DataBC.geocode",
    "جيوباي_جيوكوديرس_سمارتيستريتس_ليف_ادريس": "geopy.geocoders.smartystreets.LiveAddress",
    "جيوباي_جيوكوديرس_سمارتيستريتس_ليف_ادريس_جيوكود": "geopy.geocoders.smartystreets.LiveAddress.geocode",
    "جيوباي_جيوكوديرس_فوتون_فوتون": "geopy.geocoders.photon.Photon",
    "جيوباي_جيوكوديرس_فوتون_فوتون_اعكس": "geopy.geocoders.photon.Photon.reverse",
    "جيوباي_جيوكوديرس_فوتون_فوتون_جيوكود": "geopy.geocoders.photon.Photon.geocode",
    "جيوباي_جيوكوديرس_مابتيلير_طبّق_تيلير": "geopy.geocoders.maptiler.MapTiler",
    "جيوباي_جيوكوديرس_مابتيلير_طبّق_تيلير_اعكس": "geopy.geocoders.maptiler.MapTiler.reverse",
    "جيوباي_جيوكوديرس_مابتيلير_طبّق_تيلير_جيوكود": "geopy.geocoders.maptiler.MapTiler.geocode",
    "جيوباي_جيوكوديرس_مابكويست_طبّق_كويست": "geopy.geocoders.mapquest.MapQuest",
    "جيوباي_جيوكوديرس_مابكويست_طبّق_كويست_اعكس": "geopy.geocoders.mapquest.MapQuest.reverse",
    "جيوباي_جيوكوديرس_مابكويست_طبّق_كويست_جيوكود": "geopy.geocoders.mapquest.MapQuest.geocode",
    "جيوباي_جيوكوديرس_مابوكس_طبّق_بوكس": "geopy.geocoders.mapbox.MapBox",
    "جيوباي_جيوكوديرس_مابوكس_طبّق_بوكس_اعكس": "geopy.geocoders.mapbox.MapBox.reverse",
    "جيوباي_جيوكوديرس_مابوكس_طبّق_بوكس_جيوكود": "geopy.geocoders.mapbox.MapBox.geocode",
    "جيوباي_جيوكوديرس_نوميناتيم_نوميناتيم": "geopy.geocoders.nominatim.Nominatim",
    "جيوباي_جيوكوديرس_نوميناتيم_نوميناتيم_اعكس": "geopy.geocoders.nominatim.Nominatim.reverse",
    "جيوباي_جيوكوديرس_نوميناتيم_نوميناتيم_جيوكود": "geopy.geocoders.nominatim.Nominatim.geocode",
    "جيوباي_جيوكوديرس_هير_هير": "geopy.geocoders.here.Here",
    "جيوباي_جيوكوديرس_هير_هير_V_7": "geopy.geocoders.here.HereV7",
    "جيوباي_جيوكوديرس_هير_هير_V_7_اعكس": "geopy.geocoders.here.HereV7.reverse",
    "جيوباي_جيوكوديرس_هير_هير_V_7_جيوكود": "geopy.geocoders.here.HereV7.geocode",
    "جيوباي_جيوكوديرس_هير_هير_اعكس": "geopy.geocoders.here.Here.reverse",
    "جيوباي_جيوكوديرس_هير_هير_جيوكود": "geopy.geocoders.here.Here.geocode",
    "جيوباي_جيوكوديرس_وبينكاج_افتح_كاج": "geopy.geocoders.opencage.OpenCage",
    "جيوباي_جيوكوديرس_وبينكاج_افتح_كاج_اعكس": "geopy.geocoders.opencage.OpenCage.reverse",
    "جيوباي_جيوكوديرس_وبينكاج_افتح_كاج_جيوكود": "geopy.geocoders.opencage.OpenCage.geocode",
    "جيوباي_جيوكوديرس_وبينمابكويست_افتح_طبّق_كويست": "geopy.geocoders.openmapquest.OpenMapQuest",
    "جيوباي_جيوكوديرس_وسماب_وسماب": "geopy.geocoders.woosmap.Woosmap",
    "جيوباي_جيوكوديرس_وسماب_وسماب_اعكس": "geopy.geocoders.woosmap.Woosmap.reverse",
    "جيوباي_جيوكوديرس_وسماب_وسماب_جيوكود": "geopy.geocoders.woosmap.Woosmap.geocode",
    "جيوباي_جيوكوديرس_وهات_3_كلمات_وهات_3_كلمات": "geopy.geocoders.what3words.What3Words",
    "جيوباي_جيوكوديرس_وهات_3_كلمات_وهات_3_كلمات_V_3": "geopy.geocoders.what3words.What3WordsV3",
    "جيوباي_جيوكوديرس_وهات_3_كلمات_وهات_3_كلمات_V_3_اعكس": "geopy.geocoders.what3words.What3WordsV3.reverse",
    "جيوباي_جيوكوديرس_وهات_3_كلمات_وهات_3_كلمات_V_3_جيوكود": "geopy.geocoders.what3words.What3WordsV3.geocode",
    "جيوباي_جيوكوديرس_وهات_3_كلمات_وهات_3_كلمات_اعكس": "geopy.geocoders.what3words.What3Words.reverse",
    "جيوباي_جيوكوديرس_وهات_3_كلمات_وهات_3_كلمات_جيوكود": "geopy.geocoders.what3words.What3Words.geocode",
    "جيوباي_جيوكوديرس_يانديكس_يانديكس": "geopy.geocoders.yandex.Yandex",
    "جيوباي_جيوكوديرس_يانديكس_يانديكس_اعكس": "geopy.geocoders.yandex.Yandex.reverse",
    "جيوباي_جيوكوديرس_يانديكس_يانديكس_جيوكود": "geopy.geocoders.yandex.Yandex.geocode",
    "جيوباي_جيوكوديرس_يجنفرانك_IGN_فرانك": "geopy.geocoders.ignfrance.IGNFrance",
    "جيوباي_جيوكوديرس_يجنفرانك_IGN_فرانك_اعكس": "geopy.geocoders.ignfrance.IGNFrance.reverse",
    "جيوباي_جيوكوديرس_يجنفرانك_IGN_فرانك_جيوكود": "geopy.geocoders.ignfrance.IGNFrance.geocode",
    "جيوباي_ديستانك_جريت_سيركل": "geopy.distance.great_circle",
    "جيوباي_ديستانك_جريت_سيركل_ديستيناتيون": "geopy.distance.great_circle.destination",
    "جيوباي_ديستانك_جريت_سيركل_ميسور": "geopy.distance.great_circle.measure",
    "جيوباي_ديستانك_جيوديسيك": "geopy.distance.geodesic",
    "جيوباي_ديستانك_جيوديسيك_ديستيناتيون": "geopy.distance.geodesic.destination",
    "جيوباي_ديستانك_جيوديسيك_ضبط_يليبسويد": "geopy.distance.geodesic.set_ellipsoid",
    "جيوباي_ديستانك_جيوديسيك_ميسور": "geopy.distance.geodesic.measure",
    "جيوباي_ديستانك_ديستانك": "geopy.distance.Distance",
    "جيوباي_ديستانك_ديستانك_ديستيناتيون": "geopy.distance.Distance.destination",
    "جيوباي_ديستانك_ديستانك_ميسور": "geopy.distance.Distance.measure",
    "جيوباي_ديستانك_كمب": "geopy.distance.cmp",
    "جيوباي_ديستانك_لونلات": "geopy.distance.lonlat",
    "جيوباي_فورمات_فورمات_ديجريس": "geopy.format.format_degrees",
    "جيوباي_فورمات_فورمات_ديستانك": "geopy.format.format_distance",
    "جيوباي_لوكاتيون_لوكاتيون": "geopy.location.Location",
    "جيوباي_وتيل_اربط_صفّي": "geopy.util.join_filter",
    "جيوباي_وتيل_بيرويس": "geopy.util.pairwise",
    "جيوباي_وتيل_جلب_فيرسيون": "geopy.util.get_version",
    "جيوباي_ونيتس_اركسيكوندس": "geopy.units.arcseconds",
    "جيوباي_ونيتس_اركمينوتيس": "geopy.units.arcminutes",
    "جيوباي_ونيتس_ديجريس": "geopy.units.degrees",
    "جيوباي_ونيتس_راديانس": "geopy.units.radians",
    "جيوباي_ونيتس_فيت": "geopy.units.feet",
    "جيوباي_ونيتس_كيلوميتيرس": "geopy.units.kilometers",
    "جيوباي_ونيتس_ميتيرس": "geopy.units.meters",
    "جيوباي_ونيتس_ميليس": "geopy.units.miles",
    "جيوباي_ونيتس_ناوتيكال": "geopy.units.nautical",
    "جيوباي_يكسترا_معدل_ليميتير_أساس_معدل_ليميتير": "geopy.extra.rate_limiter.BaseRateLimiter",
    "جيوباي_يكسترا_معدل_ليميتير_اسينك_معدل_ليميتير": "geopy.extra.rate_limiter.AsyncRateLimiter",
    "جيوباي_يكسترا_معدل_ليميتير_معدل_ليميتير": "geopy.extra.rate_limiter.RateLimiter",
    "جيوباي_يكسك_جيوبي_خطأ": "geopy.exc.GeopyError",
    "جيوباي_يكسك_جيوكودير_اوثينتيكاتيون_فيلور": "geopy.exc.GeocoderAuthenticationFailure",
    "جيوباي_يكسك_جيوكودير_بارس_خطأ": "geopy.exc.GeocoderParseError",
    "جيوباي_يكسك_جيوكودير_تيميد_اوت": "geopy.exc.GeocoderTimedOut",
    "جيوباي_يكسك_جيوكودير_سيرفيك_خطأ": "geopy.exc.GeocoderServiceError",
    "جيوباي_يكسك_جيوكودير_كوتا_يكسيديد": "geopy.exc.GeocoderQuotaExceeded",
    "جيوباي_يكسك_جيوكودير_كويري_خطأ": "geopy.exc.GeocoderQueryError",
    "جيوباي_يكسك_جيوكودير_معدل_ليميتيد": "geopy.exc.GeocoderRateLimited",
    "جيوباي_يكسك_جيوكودير_نوت_فاوند": "geopy.exc.GeocoderNotFound",
    "جيوباي_يكسك_جيوكودير_ونافيلابل": "geopy.exc.GeocoderUnavailable",
    "جيوباي_يكسك_جيوكودير_ينسوفيسينت_بريفيليجيس": "geopy.exc.GeocoderInsufficientPrivileges",
    "جيوباي_يكسك_كونفيجوراتيون_خطأ": "geopy.exc.ConfigurationError",
}

GEOPY_CONSTS = {
    "جيوباي_بوينت_PRIME": "geopy.point.PRIME",
    "جيوباي_بوينت_داوبل_PRIME": "geopy.point.DOUBLE_PRIME",
    "جيوباي_بوينت_ديجري": "geopy.point.DEGREE",
    "جيوباي_جيوكوديرس_اركجيس_افتراضي_WKID": "geopy.geocoders.arcgis.DEFAULT_WKID",
    "جيوباي_ديستانك_EARTH_راديوس": "geopy.distance.EARTH_RADIUS",
    "جيوباي_فورمات_ABBR_اركسيك": "geopy.format.ABBR_ARCSEC",
    "جيوباي_فورمات_ABBR_اركمين": "geopy.format.ABBR_ARCMIN",
    "جيوباي_فورمات_ABBR_ديجري": "geopy.format.ABBR_DEGREE",
    "جيوباي_فورمات_ASCII_PRIME": "geopy.format.ASCII_PRIME",
    "جيوباي_فورمات_ASCII_داوبل_PRIME": "geopy.format.ASCII_DOUBLE_PRIME",
    "جيوباي_فورمات_ASCII_ديجري": "geopy.format.ASCII_DEGREE",
    "جيوباي_فورمات_HTML_PRIME": "geopy.format.HTML_PRIME",
    "جيوباي_فورمات_HTML_داوبل_PRIME": "geopy.format.HTML_DOUBLE_PRIME",
    "جيوباي_فورمات_HTML_ديجري": "geopy.format.HTML_DEGREE",
    "جيوباي_فورمات_PRIME": "geopy.format.PRIME",
    "جيوباي_فورمات_XML_HEX_PRIME": "geopy.format.XML_HEX_PRIME",
    "جيوباي_فورمات_XML_HEX_داوبل_PRIME": "geopy.format.XML_HEX_DOUBLE_PRIME",
    "جيوباي_فورمات_XML_HEX_ديجري": "geopy.format.XML_HEX_DEGREE",
    "جيوباي_فورمات_XML_ديسيمال_PRIME": "geopy.format.XML_DECIMAL_PRIME",
    "جيوباي_فورمات_XML_ديسيمال_داوبل_PRIME": "geopy.format.XML_DECIMAL_DOUBLE_PRIME",
    "جيوباي_فورمات_XML_ديسيمال_ديجري": "geopy.format.XML_DECIMAL_DEGREE",
    "جيوباي_فورمات_داوبل_PRIME": "geopy.format.DOUBLE_PRIME",
    "جيوباي_فورمات_ديجري": "geopy.format.DEGREE",
    "جيوباي_فورمات_ديجريس_فورمات": "geopy.format.DEGREES_FORMAT",
    "جيوباي_فورمات_ديستانك_فورمات": "geopy.format.DISTANCE_FORMAT",
    "جيوباي_فورمات_لاتين1_ديجري": "geopy.format.LATIN1_DEGREE",
}

IMPORT_MODULES = ['geopy', 'geopy.adapters', 'geopy.distance', 'geopy.exc', 'geopy.extra.rate_limiter', 'geopy.format', 'geopy.geocoders', 'geopy.geocoders.arcgis', 'geopy.geocoders.azure', 'geopy.geocoders.baidu', 'geopy.geocoders.banfrance', 'geopy.geocoders.base', 'geopy.geocoders.bing', 'geopy.geocoders.databc', 'geopy.geocoders.geocodeearth', 'geopy.geocoders.geocodio', 'geopy.geocoders.geokeo', 'geopy.geocoders.geolake', 'geopy.geocoders.geonames', 'geopy.geocoders.google', 'geopy.geocoders.here', 'geopy.geocoders.ignfrance', 'geopy.geocoders.mapbox', 'geopy.geocoders.mapquest', 'geopy.geocoders.maptiler', 'geopy.geocoders.nominatim', 'geopy.geocoders.opencage', 'geopy.geocoders.openmapquest', 'geopy.geocoders.pelias', 'geopy.geocoders.photon', 'geopy.geocoders.pickpoint', 'geopy.geocoders.smartystreets', 'geopy.geocoders.tomtom', 'geopy.geocoders.what3words', 'geopy.geocoders.woosmap', 'geopy.geocoders.yandex', 'geopy.location', 'geopy.point', 'geopy.timezone', 'geopy.units', 'geopy.util']
IMPORT_CHECK = r"(?<![\w.])(?:geopy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GEOPY_HELP = [
    "# geopy - الإحداثيات",
]

_GEOPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _geopy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GEOPY_CONSTS:
        return GEOPY_CONSTS[word]
    if word in GEOPY_FUNCS:
        return GEOPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GEOPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GEOPY_TOKEN.sub(_geopy_replace, text)
