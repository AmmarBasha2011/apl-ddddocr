"""مولّد تلقائياً — مكتبة ddddocr لـ APL.

مكتبة ddddocr للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ddddocr، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DDDDOCR_FUNCS = {
    "دوكر_ابي_راوتيس_إنشاء_راوتيس": "ddddocr.api.routes.create_routes",
    "دوكر_ابي_سيرفير_إنشاء_اب": "ddddocr.api.server.create_app",
    "دوكر_ابي_سيرفير_دوكر_سيرفيك": "ddddocr.api.server.DDDDOCRService",
    "دوكر_ابي_سيرفير_دوكر_سيرفيك_توجل_فيتور": "ddddocr.api.server.DDDDOCRService.toggle_feature",
    "دوكر_ابي_سيرفير_دوكر_سيرفيك_جلب_ستاتوس": "ddddocr.api.server.DDDDOCRService.get_status",
    "دوكر_ابي_سيرفير_دوكر_سيرفيك_سويتش_موديل": "ddddocr.api.server.DDDDOCRService.switch_model",
    "دوكر_ابي_سيرفير_دوكر_سيرفيك_ينيتياليز": "ddddocr.api.server.DDDDOCRService.initialize",
    "دوكر_ابي_سيرفير_شغّل_سيرفير": "ddddocr.api.server.run_server",
    "دوكر_ابي_سيرفير_ليفيسبان": "ddddocr.api.server.lifespan",
    "دوكر_ابي_مكب_MCP_هاندلير": "ddddocr.api.mcp.MCPHandler",
    "دوكر_ابي_موديلس_API_ريسبونس": "ddddocr.api.models.APIResponse",
    "دوكر_ابي_موديلس_MCP_ريسبونس": "ddddocr.api.models.MCPResponse",
    "دوكر_ابي_موديلس_MCP_ريكويست": "ddddocr.api.models.MCPRequest",
    "دوكر_ابي_موديلس_MCP_كابابيليتيس": "ddddocr.api.models.MCPCapabilities",
    "دوكر_ابي_موديلس_OCR_ريسبونس": "ddddocr.api.models.OCRResponse",
    "دوكر_ابي_موديلس_OCR_ريكويست": "ddddocr.api.models.OCRRequest",
    "دوكر_ابي_موديلس_توجل_فيتور_ريكويست": "ddddocr.api.models.ToggleFeatureRequest",
    "دوكر_ابي_موديلس_ديتيكتيون_ريسبونس": "ddddocr.api.models.DetectionResponse",
    "دوكر_ابي_موديلس_ديتيكتيون_ريكويست": "ddddocr.api.models.DetectionRequest",
    "دوكر_ابي_موديلس_ستاتوس_ريسبونس": "ddddocr.api.models.StatusResponse",
    "دوكر_ابي_موديلس_سليد_ريسبونس": "ddddocr.api.models.SlideResponse",
    "دوكر_ابي_موديلس_سليد_طابق_ريكويست": "ddddocr.api.models.SlideMatchRequest",
    "دوكر_ابي_موديلس_سليد_كومباريسون_ريكويست": "ddddocr.api.models.SlideComparisonRequest",
    "دوكر_ابي_موديلس_سويتش_موديل_ريكويست": "ddddocr.api.models.SwitchModelRequest",
    "دوكر_ابي_موديلس_ينيتياليز_ريكويست": "ddddocr.api.models.InitializeRequest",
    "دوكر_بريبروسيسينج_كولور_صفّي_كولور_صفّي": "ddddocr.preprocessing.color_filter.ColorFilter",
    "دوكر_بريبروسيسينج_كولور_صفّي_كولور_صفّي_أضف_بريسيت_كولور": "ddddocr.preprocessing.color_filter.ColorFilter.add_preset_color",
    "دوكر_بريبروسيسينج_كولور_صفّي_كولور_صفّي_أضف_كولور_مدى": "ddddocr.preprocessing.color_filter.ColorFilter.add_color_range",
    "دوكر_بريبروسيسينج_كولور_صفّي_كولور_صفّي_امسح_رانجيس": "ddddocr.preprocessing.color_filter.ColorFilter.clear_ranges",
    "دوكر_بريبروسيسينج_كولور_صفّي_كولور_صفّي_جلب_افيلابل_كولورس": "ddddocr.preprocessing.color_filter.ColorFilter.get_available_colors",
    "دوكر_بريبروسيسينج_كولور_صفّي_كولور_صفّي_جلب_رانجيس": "ddddocr.preprocessing.color_filter.ColorFilter.get_ranges",
    "دوكر_بريبروسيسينج_كولور_صفّي_كولور_صفّي_جلب_كولور_مدى": "ddddocr.preprocessing.color_filter.ColorFilter.get_color_range",
    "دوكر_بريبروسيسينج_كولور_صفّي_كولور_صفّي_جلب_ماسك": "ddddocr.preprocessing.color_filter.ColorFilter.get_mask",
    "دوكر_بريبروسيسينج_كولور_صفّي_كولور_صفّي_صفّي_يماج": "ddddocr.preprocessing.color_filter.ColorFilter.filter_image",
    "دوكر_بريبروسيسينج_يماج_بروسيسور_يماج_بروسيسور": "ddddocr.preprocessing.image_processor.ImageProcessor",
    "دوكر_بريبروسيسينج_يماج_بروسيسور_يماج_بروسيسور_احذف_نويس": "ddddocr.preprocessing.image_processor.ImageProcessor.remove_noise",
    "دوكر_بريبروسيسينج_يماج_بروسيسور_يماج_بروسيسور_بريبروسيس_فور_وكر": "ddddocr.preprocessing.image_processor.ImageProcessor.preprocess_for_ocr",
    "دوكر_بريبروسيسينج_يماج_بروسيسور_يماج_بروسيسور_بيناريز_يماج": "ddddocr.preprocessing.image_processor.ImageProcessor.binarize_image",
    "دوكر_بريبروسيسينج_يماج_بروسيسور_يماج_بروسيسور_ريسيز_يماج": "ddddocr.preprocessing.image_processor.ImageProcessor.resize_image",
    "دوكر_بريبروسيسينج_يماج_بروسيسور_يماج_بروسيسور_كونفيرت_إلى_جريسكال": "ddddocr.preprocessing.image_processor.ImageProcessor.convert_to_grayscale",
    "دوكر_بريبروسيسينج_يماج_بروسيسور_يماج_بروسيسور_نورماليز_يماج": "ddddocr.preprocessing.image_processor.ImageProcessor.normalize_image",
    "دوكر_بريبروسيسينج_يماج_بروسيسور_يماج_بروسيسور_ينهانك_شاربنيس": "ddddocr.preprocessing.image_processor.ImageProcessor.enhance_sharpness",
    "دوكر_بريبروسيسينج_يماج_بروسيسور_يماج_بروسيسور_ينهانك_كونتراست": "ddddocr.preprocessing.image_processor.ImageProcessor.enhance_contrast",
    "دوكر_كور_أساس_أساس_ينجين": "ddddocr.core.base.BaseEngine",
    "دوكر_كور_أساس_أساس_ينجين_بريديكت": "ddddocr.core.base.BaseEngine.predict",
    "دوكر_كور_أساس_أساس_ينجين_جلب_موديل_معلومات": "ddddocr.core.base.BaseEngine.get_model_info",
    "دوكر_كور_أساس_أساس_ينجين_سويتش_ديفيك": "ddddocr.core.base.BaseEngine.switch_device",
    "دوكر_كور_أساس_أساس_ينجين_كلينوب": "ddddocr.core.base.BaseEngine.cleanup",
    "دوكر_كور_أساس_أساس_ينجين_هل_ريدي": "ddddocr.core.base.BaseEngine.is_ready",
    "دوكر_كور_أساس_أساس_ينجين_ينيتياليز": "ddddocr.core.base.BaseEngine.initialize",
    "دوكر_كور_ديتيكتيون_ينجين_ديتيكتيون_ينجين": "ddddocr.core.detection_engine.DetectionEngine",
    "دوكر_كور_ديتيكتيون_ينجين_ديتيكتيون_ينجين_بريبروك": "ddddocr.core.detection_engine.DetectionEngine.preproc",
    "دوكر_كور_ديتيكتيون_ينجين_ديتيكتيون_ينجين_بريديكت": "ddddocr.core.detection_engine.DetectionEngine.predict",
    "دوكر_كور_ديتيكتيون_ينجين_ديتيكتيون_ينجين_جلب_بوكس": "ddddocr.core.detection_engine.DetectionEngine.get_bbox",
    "دوكر_كور_ديتيكتيون_ينجين_ديتيكتيون_ينجين_ديمو_بوستبروسيس": "ddddocr.core.detection_engine.DetectionEngine.demo_postprocess",
    "دوكر_كور_ديتيكتيون_ينجين_ديتيكتيون_ينجين_مولتيكلاس_نمس": "ddddocr.core.detection_engine.DetectionEngine.multiclass_nms",
    "دوكر_كور_ديتيكتيون_ينجين_ديتيكتيون_ينجين_مولتيكلاس_نمس_كلاس_اجنوستيك": "ddddocr.core.detection_engine.DetectionEngine.multiclass_nms_class_agnostic",
    "دوكر_كور_ديتيكتيون_ينجين_ديتيكتيون_ينجين_نمس": "ddddocr.core.detection_engine.DetectionEngine.nms",
    "دوكر_كور_ديتيكتيون_ينجين_ديتيكتيون_ينجين_ينيتياليز": "ddddocr.core.detection_engine.DetectionEngine.initialize",
    "دوكر_كور_سليد_ينجين_سليد_ينجين": "ddddocr.core.slide_engine.SlideEngine",
    "دوكر_كور_سليد_ينجين_سليد_ينجين_بريديكت": "ddddocr.core.slide_engine.SlideEngine.predict",
    "دوكر_كور_سليد_ينجين_سليد_ينجين_سليد_طابق": "ddddocr.core.slide_engine.SlideEngine.slide_match",
    "دوكر_كور_سليد_ينجين_سليد_ينجين_سليد_كومباريسون": "ddddocr.core.slide_engine.SlideEngine.slide_comparison",
    "دوكر_كور_سليد_ينجين_سليد_ينجين_كلينوب": "ddddocr.core.slide_engine.SlideEngine.cleanup",
    "دوكر_كور_سليد_ينجين_سليد_ينجين_هل_ريدي": "ddddocr.core.slide_engine.SlideEngine.is_ready",
    "دوكر_كور_سليد_ينجين_سليد_ينجين_ينيتياليز": "ddddocr.core.slide_engine.SlideEngine.initialize",
    "دوكر_كور_وكر_ينجين_OCR_ينجين": "ddddocr.core.ocr_engine.OCREngine",
    "دوكر_كور_وكر_ينجين_OCR_ينجين_بريديكت": "ddddocr.core.ocr_engine.OCREngine.predict",
    "دوكر_كور_وكر_ينجين_OCR_ينجين_جلب_تشارسيت": "ddddocr.core.ocr_engine.OCREngine.get_charset",
    "دوكر_كور_وكر_ينجين_OCR_ينجين_ضبط_تشارسيت_مدى": "ddddocr.core.ocr_engine.OCREngine.set_charset_range",
    "دوكر_كور_وكر_ينجين_OCR_ينجين_ينيتياليز": "ddddocr.core.ocr_engine.OCREngine.initialize",
    "دوكر_كومبات_ف_1_د_وكر": "ddddocr.compat.v1.DdddOcr",
    "دوكر_كومبات_ف_1_د_وكر_جلب_تشارسيت": "ddddocr.compat.v1.DdddOcr.get_charset",
    "دوكر_كومبات_ف_1_د_وكر_جلب_موديل_معلومات": "ddddocr.compat.v1.DdddOcr.get_model_info",
    "دوكر_كومبات_ف_1_د_وكر_ديتيكتيون": "ddddocr.compat.v1.DdddOcr.detection",
    "دوكر_كومبات_ف_1_د_وكر_سليد_طابق": "ddddocr.compat.v1.DdddOcr.slide_match",
    "دوكر_كومبات_ف_1_د_وكر_سليد_كومباريسون": "ddddocr.compat.v1.DdddOcr.slide_comparison",
    "دوكر_كومبات_ف_1_د_وكر_سويتش_ديفيك": "ddddocr.compat.v1.DdddOcr.switch_device",
    "دوكر_كومبات_ف_1_د_وكر_ضبط_رانجيس": "ddddocr.compat.v1.DdddOcr.set_ranges",
    "دوكر_كومبات_ف_1_د_وكر_كلاسيفيكاتيون": "ddddocr.compat.v1.DdddOcr.classification",
    "دوكر_كومبات_ف_1_د_وكر_كلينوب": "ddddocr.compat.v1.DdddOcr.cleanup",
    "دوكر_موديلس_تشارسيت_ماناجير_تشارسيت_ماناجير": "ddddocr.models.charset_manager.CharsetManager",
    "دوكر_موديلس_تشارسيت_ماناجير_تشارسيت_ماناجير_امسح_رانجيس": "ddddocr.models.charset_manager.CharsetManager.clear_ranges",
    "دوكر_موديلس_تشارسيت_ماناجير_تشارسيت_ماناجير_جلب_تشارسيت": "ddddocr.models.charset_manager.CharsetManager.get_charset",
    "دوكر_موديلس_تشارسيت_ماناجير_تشارسيت_ماناجير_جلب_تشارسيت_حجم": "ddddocr.models.charset_manager.CharsetManager.get_charset_size",
    "دوكر_موديلس_تشارسيت_ماناجير_تشارسيت_ماناجير_جلب_تشارسيت_مدى": "ddddocr.models.charset_manager.CharsetManager.get_charset_range",
    "دوكر_موديلس_تشارسيت_ماناجير_تشارسيت_ماناجير_جلب_فاليد_ينديسيس": "ddddocr.models.charset_manager.CharsetManager.get_valid_indices",
    "دوكر_موديلس_تشارسيت_ماناجير_تشارسيت_ماناجير_جلب_مدى_حجم": "ddddocr.models.charset_manager.CharsetManager.get_range_size",
    "دوكر_موديلس_تشارسيت_ماناجير_تشارسيت_ماناجير_حرف_إلى_فهرس": "ddddocr.models.charset_manager.CharsetManager.char_to_index",
    "دوكر_موديلس_تشارسيت_ماناجير_تشارسيت_ماناجير_حمّل_افتراضي_تشارسيت": "ddddocr.models.charset_manager.CharsetManager.load_default_charset",
    "دوكر_موديلس_تشارسيت_ماناجير_تشارسيت_ماناجير_حمّل_كوستوم_تشارسيت": "ddddocr.models.charset_manager.CharsetManager.load_custom_charset",
    "دوكر_موديلس_تشارسيت_ماناجير_تشارسيت_ماناجير_صفّي_نص": "ddddocr.models.charset_manager.CharsetManager.filter_text",
    "دوكر_موديلس_تشارسيت_ماناجير_تشارسيت_ماناجير_ضبط_رانجيس": "ddddocr.models.charset_manager.CharsetManager.set_ranges",
    "دوكر_موديلس_تشارسيت_ماناجير_تشارسيت_ماناجير_فهرس_إلى_حرف": "ddddocr.models.charset_manager.CharsetManager.index_to_char",
    "دوكر_موديلس_تشارسيت_ماناجير_تشارسيت_ماناجير_هل_فاليد_حرف": "ddddocr.models.charset_manager.CharsetManager.is_valid_char",
    "دوكر_موديلس_موديل_لودير_موديل_لودير": "ddddocr.models.model_loader.ModelLoader",
    "دوكر_موديلس_موديل_لودير_موديل_لودير_جلب_افيلابل_بروفيديرس": "ddddocr.models.model_loader.ModelLoader.get_available_providers",
    "دوكر_موديلس_موديل_لودير_موديل_لودير_جلب_موديل_معلومات": "ddddocr.models.model_loader.ModelLoader.get_model_info",
    "دوكر_موديلس_موديل_لودير_موديل_لودير_حمّل_ديتيكتيون_موديل": "ddddocr.models.model_loader.ModelLoader.load_detection_model",
    "دوكر_موديلس_موديل_لودير_موديل_لودير_حمّل_كوستوم_موديل": "ddddocr.models.model_loader.ModelLoader.load_custom_model",
    "دوكر_موديلس_موديل_لودير_موديل_لودير_حمّل_موديل": "ddddocr.models.model_loader.ModelLoader.load_model",
    "دوكر_موديلس_موديل_لودير_موديل_لودير_حمّل_وكر_موديل": "ddddocr.models.model_loader.ModelLoader.load_ocr_model",
    "دوكر_موديلس_موديل_لودير_موديل_لودير_سويتش_بروفيدير": "ddddocr.models.model_loader.ModelLoader.switch_provider",
    "دوكر_موديلس_موديل_لودير_موديل_لودير_فاليدات_موديل_كومباتيبيليتي": "ddddocr.models.model_loader.ModelLoader.validate_model_compatibility",
    "دوكر_وتيلس_فاليداتورس_فاليدات_تشارسيت_مدى": "ddddocr.utils.validators.validate_charset_range",
    "دوكر_وتيلس_فاليداتورس_فاليدات_كولور_صفّي_بارامس": "ddddocr.utils.validators.validate_color_filter_params",
    "دوكر_وتيلس_فاليداتورس_فاليدات_موديل_إعداد": "ddddocr.utils.validators.validate_model_config",
    "دوكر_وتيلس_فاليداتورس_فاليدات_يماج_ينبوت": "ddddocr.utils.validators.validate_image_input",
    "دوكر_وتيلس_كومبات_أساس_64_إلى_يماج": "ddddocr.utils.compat.base64_to_image",
    "دوكر_وتيلس_كومبات_بنج_رجبا_بلاك_بريبروسيس": "ddddocr.utils.compat.png_rgba_black_preprocess",
    "دوكر_وتيلس_كومبات_جلب_يمج_أساس_64": "ddddocr.utils.compat.get_img_base64",
    "دوكر_وتيلس_كومبات_د_وكر_ينبوت_خطأ": "ddddocr.utils.compat.DdddOcrInputError",
    "دوكر_وتيلس_كومبات_نوع_خطأ": "ddddocr.utils.compat.TypeError",
    "دوكر_وتيلس_كومبات_ينفاليد_يماج_خطأ": "ddddocr.utils.compat.InvalidImageError",
    "دوكر_وتيلس_يكسيبتيونس_دوكر_خطأ": "ddddocr.utils.exceptions.DDDDOCRError",
    "دوكر_وتيلس_يكسيبتيونس_ساف_يمبورت_وبينكف": "ddddocr.utils.exceptions.safe_import_opencv",
    "دوكر_وتيلس_يكسيبتيونس_موديل_حمّل_خطأ": "ddddocr.utils.exceptions.ModelLoadError",
    "دوكر_وتيلس_يكسيبتيونس_نوع_خطأ": "ddddocr.utils.exceptions.TypeError",
    "دوكر_وتيلس_يكسيبتيونس_هاندل_وبينكف_يمبورت_خطأ": "ddddocr.utils.exceptions.handle_opencv_import_error",
    "دوكر_وتيلس_يكسيبتيونس_يماج_بروسيس_خطأ": "ddddocr.utils.exceptions.ImageProcessError",
    "دوكر_وتيلس_يماج_يو_أساس_64_إلى_يماج": "ddddocr.utils.image_io.base64_to_image",
    "دوكر_وتيلس_يماج_يو_بنج_رجبا_بلاك_بريبروسيس": "ddddocr.utils.image_io.png_rgba_black_preprocess",
    "دوكر_وتيلس_يماج_يو_جلب_يمج_أساس_64": "ddddocr.utils.image_io.get_img_base64",
    "دوكر_وتيلس_يماج_يو_حمّل_يماج_فروم_ينبوت": "ddddocr.utils.image_io.load_image_from_input",
    "دوكر_وتيلس_يماج_يو_نومبي_إلى_يماج": "ddddocr.utils.image_io.numpy_to_image",
    "دوكر_وتيلس_يماج_يو_يماج_إلى_نومبي": "ddddocr.utils.image_io.image_to_numpy",
}

DDDDOCR_CONSTS = {
    "دوكر_MAX_IMAGE_BYTES": "ddddocr.MAX_IMAGE_BYTES",
    "دوكر_MAX_IMAGE_SIDE": "ddddocr.MAX_IMAGE_SIDE",
    "دوكر_وتيلس_MAX_IMAGE_BYTES": "ddddocr.utils.MAX_IMAGE_BYTES",
    "دوكر_وتيلس_MAX_IMAGE_SIDE": "ddddocr.utils.MAX_IMAGE_SIDE",
    "دوكر_وتيلس_كومبات_MAX_IMAGE_BYTES": "ddddocr.utils.compat.MAX_IMAGE_BYTES",
    "دوكر_وتيلس_كومبات_MAX_IMAGE_SIDE": "ddddocr.utils.compat.MAX_IMAGE_SIDE",
}

IMPORT_MODULES = ['ddddocr', 'ddddocr.api.app', 'ddddocr.api.mcp', 'ddddocr.api.models', 'ddddocr.api.routes', 'ddddocr.api.server', 'ddddocr.compat.v1', 'ddddocr.core.base', 'ddddocr.core.detection_engine', 'ddddocr.core.ocr_engine', 'ddddocr.core.slide_engine', 'ddddocr.models.charset_manager', 'ddddocr.models.model_loader', 'ddddocr.preprocessing.color_filter', 'ddddocr.preprocessing.image_processor', 'ddddocr.utils', 'ddddocr.utils.compat', 'ddddocr.utils.exceptions', 'ddddocr.utils.image_io', 'ddddocr.utils.validators']
IMPORT_CHECK = r"(?<![\w.])(?:ddddocr)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DDDDOCR_HELP = [
    "# ddddocr - مكتبة ddddocr للغة APL",
]

_DDDDOCR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ddddocr_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DDDDOCR_CONSTS:
        return DDDDOCR_CONSTS[word]
    if word in DDDDOCR_FUNCS:
        return DDDDOCR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DDDDOCR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DDDDOCR_TOKEN.sub(_ddddocr_replace, text)
