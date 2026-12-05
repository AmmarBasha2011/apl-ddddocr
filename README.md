# مكتبة ddddocr للغة APL

مكتبة ddddocr للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ddddocr`.

## التثبيت

```
عمار مكتبة تحميل ddddocr
```

أو من داخل مشروعك:

```apl
استورد ddddocr
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ddddocr`، فلازم تكون متسطبة:

```
pip install ddddocr
```

## الكلمات اللي بتضيفها

**132 عنصراً عربياً** (الدوال: 126، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دوكر_ابي_راوتيس_إنشاء_راوتيس` | `ddddocr.api.routes.create_routes` | دالة |
| `دوكر_ابي_سيرفير_إنشاء_اب` | `ddddocr.api.server.create_app` | دالة |
| `دوكر_ابي_سيرفير_دوكر_سيرفيك` | `ddddocr.api.server.DDDDOCRService` | دالة |
| `دوكر_ابي_سيرفير_دوكر_سيرفيك_توجل_فيتور` | `ddddocr.api.server.DDDDOCRService.toggle_feature` | دالة |
| `دوكر_ابي_سيرفير_دوكر_سيرفيك_جلب_ستاتوس` | `ddddocr.api.server.DDDDOCRService.get_status` | دالة |
| `دوكر_ابي_سيرفير_دوكر_سيرفيك_سويتش_موديل` | `ddddocr.api.server.DDDDOCRService.switch_model` | دالة |
| `دوكر_ابي_سيرفير_دوكر_سيرفيك_ينيتياليز` | `ddddocr.api.server.DDDDOCRService.initialize` | دالة |
| `دوكر_ابي_سيرفير_شغّل_سيرفير` | `ddddocr.api.server.run_server` | دالة |
| `دوكر_ابي_سيرفير_ليفيسبان` | `ddddocr.api.server.lifespan` | دالة |
| `دوكر_ابي_مكب_MCP_هاندلير` | `ddddocr.api.mcp.MCPHandler` | دالة |
| `دوكر_ابي_موديلس_API_ريسبونس` | `ddddocr.api.models.APIResponse` | دالة |
| `دوكر_ابي_موديلس_MCP_ريسبونس` | `ddddocr.api.models.MCPResponse` | دالة |
| `دوكر_ابي_موديلس_MCP_ريكويست` | `ddddocr.api.models.MCPRequest` | دالة |
| `دوكر_ابي_موديلس_MCP_كابابيليتيس` | `ddddocr.api.models.MCPCapabilities` | دالة |
| `دوكر_ابي_موديلس_OCR_ريسبونس` | `ddddocr.api.models.OCRResponse` | دالة |
| `دوكر_ابي_موديلس_OCR_ريكويست` | `ddddocr.api.models.OCRRequest` | دالة |
| `دوكر_ابي_موديلس_توجل_فيتور_ريكويست` | `ddddocr.api.models.ToggleFeatureRequest` | دالة |
| `دوكر_ابي_موديلس_ديتيكتيون_ريسبونس` | `ddddocr.api.models.DetectionResponse` | دالة |
| `دوكر_ابي_موديلس_ديتيكتيون_ريكويست` | `ddddocr.api.models.DetectionRequest` | دالة |
| `دوكر_ابي_موديلس_ستاتوس_ريسبونس` | `ddddocr.api.models.StatusResponse` | دالة |
| `دوكر_ابي_موديلس_سليد_ريسبونس` | `ddddocr.api.models.SlideResponse` | دالة |
| `دوكر_ابي_موديلس_سليد_طابق_ريكويست` | `ddddocr.api.models.SlideMatchRequest` | دالة |
| `دوكر_ابي_موديلس_سليد_كومباريسون_ريكويست` | `ddddocr.api.models.SlideComparisonRequest` | دالة |
| `دوكر_ابي_موديلس_سويتش_موديل_ريكويست` | `ddddocr.api.models.SwitchModelRequest` | دالة |
| `دوكر_ابي_موديلس_ينيتياليز_ريكويست` | `ddddocr.api.models.InitializeRequest` | دالة |
| `دوكر_بريبروسيسينج_كولور_صفّي_كولور_صفّي` | `ddddocr.preprocessing.color_filter.ColorFilter` | دالة |
| `دوكر_بريبروسيسينج_كولور_صفّي_كولور_صفّي_أضف_بريسيت_كولور` | `ddddocr.preprocessing.color_filter.ColorFilter.add_preset_color` | دالة |
| `دوكر_بريبروسيسينج_كولور_صفّي_كولور_صفّي_أضف_كولور_مدى` | `ddddocr.preprocessing.color_filter.ColorFilter.add_color_range` | دالة |
| `دوكر_بريبروسيسينج_كولور_صفّي_كولور_صفّي_امسح_رانجيس` | `ddddocr.preprocessing.color_filter.ColorFilter.clear_ranges` | دالة |
| `دوكر_بريبروسيسينج_كولور_صفّي_كولور_صفّي_جلب_افيلابل_كولورس` | `ddddocr.preprocessing.color_filter.ColorFilter.get_available_colors` | دالة |
| `دوكر_بريبروسيسينج_كولور_صفّي_كولور_صفّي_جلب_رانجيس` | `ddddocr.preprocessing.color_filter.ColorFilter.get_ranges` | دالة |
| `دوكر_بريبروسيسينج_كولور_صفّي_كولور_صفّي_جلب_كولور_مدى` | `ddddocr.preprocessing.color_filter.ColorFilter.get_color_range` | دالة |
| `دوكر_بريبروسيسينج_كولور_صفّي_كولور_صفّي_جلب_ماسك` | `ddddocr.preprocessing.color_filter.ColorFilter.get_mask` | دالة |
| `دوكر_بريبروسيسينج_كولور_صفّي_كولور_صفّي_صفّي_يماج` | `ddddocr.preprocessing.color_filter.ColorFilter.filter_image` | دالة |
| `دوكر_بريبروسيسينج_يماج_بروسيسور_يماج_بروسيسور` | `ddddocr.preprocessing.image_processor.ImageProcessor` | دالة |
| `دوكر_بريبروسيسينج_يماج_بروسيسور_يماج_بروسيسور_احذف_نويس` | `ddddocr.preprocessing.image_processor.ImageProcessor.remove_noise` | دالة |
| `دوكر_بريبروسيسينج_يماج_بروسيسور_يماج_بروسيسور_بريبروسيس_فور_وكر` | `ddddocr.preprocessing.image_processor.ImageProcessor.preprocess_for_ocr` | دالة |
| `دوكر_بريبروسيسينج_يماج_بروسيسور_يماج_بروسيسور_بيناريز_يماج` | `ddddocr.preprocessing.image_processor.ImageProcessor.binarize_image` | دالة |
| `دوكر_بريبروسيسينج_يماج_بروسيسور_يماج_بروسيسور_ريسيز_يماج` | `ddddocr.preprocessing.image_processor.ImageProcessor.resize_image` | دالة |
| `دوكر_بريبروسيسينج_يماج_بروسيسور_يماج_بروسيسور_كونفيرت_إلى_جريسكال` | `ddddocr.preprocessing.image_processor.ImageProcessor.convert_to_grayscale` | دالة |
| `دوكر_بريبروسيسينج_يماج_بروسيسور_يماج_بروسيسور_نورماليز_يماج` | `ddddocr.preprocessing.image_processor.ImageProcessor.normalize_image` | دالة |
| `دوكر_بريبروسيسينج_يماج_بروسيسور_يماج_بروسيسور_ينهانك_شاربنيس` | `ddddocr.preprocessing.image_processor.ImageProcessor.enhance_sharpness` | دالة |
| `دوكر_بريبروسيسينج_يماج_بروسيسور_يماج_بروسيسور_ينهانك_كونتراست` | `ddddocr.preprocessing.image_processor.ImageProcessor.enhance_contrast` | دالة |
| `دوكر_كور_أساس_أساس_ينجين` | `ddddocr.core.base.BaseEngine` | دالة |
| `دوكر_كور_أساس_أساس_ينجين_بريديكت` | `ddddocr.core.base.BaseEngine.predict` | دالة |
| `دوكر_كور_أساس_أساس_ينجين_جلب_موديل_معلومات` | `ddddocr.core.base.BaseEngine.get_model_info` | دالة |
| `دوكر_كور_أساس_أساس_ينجين_سويتش_ديفيك` | `ddddocr.core.base.BaseEngine.switch_device` | دالة |
| `دوكر_كور_أساس_أساس_ينجين_كلينوب` | `ddddocr.core.base.BaseEngine.cleanup` | دالة |
| `دوكر_كور_أساس_أساس_ينجين_هل_ريدي` | `ddddocr.core.base.BaseEngine.is_ready` | دالة |
| `دوكر_كور_أساس_أساس_ينجين_ينيتياليز` | `ddddocr.core.base.BaseEngine.initialize` | دالة |
| `دوكر_كور_ديتيكتيون_ينجين_ديتيكتيون_ينجين` | `ddddocr.core.detection_engine.DetectionEngine` | دالة |
| `دوكر_كور_ديتيكتيون_ينجين_ديتيكتيون_ينجين_بريبروك` | `ddddocr.core.detection_engine.DetectionEngine.preproc` | دالة |
| `دوكر_كور_ديتيكتيون_ينجين_ديتيكتيون_ينجين_بريديكت` | `ddddocr.core.detection_engine.DetectionEngine.predict` | دالة |
| `دوكر_كور_ديتيكتيون_ينجين_ديتيكتيون_ينجين_جلب_بوكس` | `ddddocr.core.detection_engine.DetectionEngine.get_bbox` | دالة |
| `دوكر_كور_ديتيكتيون_ينجين_ديتيكتيون_ينجين_ديمو_بوستبروسيس` | `ddddocr.core.detection_engine.DetectionEngine.demo_postprocess` | دالة |
| `دوكر_كور_ديتيكتيون_ينجين_ديتيكتيون_ينجين_مولتيكلاس_نمس` | `ddddocr.core.detection_engine.DetectionEngine.multiclass_nms` | دالة |
| `دوكر_كور_ديتيكتيون_ينجين_ديتيكتيون_ينجين_مولتيكلاس_نمس_كلاس_اجنوستيك` | `ddddocr.core.detection_engine.DetectionEngine.multiclass_nms_class_agnostic` | دالة |
| `دوكر_كور_ديتيكتيون_ينجين_ديتيكتيون_ينجين_نمس` | `ddddocr.core.detection_engine.DetectionEngine.nms` | دالة |
| `دوكر_كور_ديتيكتيون_ينجين_ديتيكتيون_ينجين_ينيتياليز` | `ddddocr.core.detection_engine.DetectionEngine.initialize` | دالة |
| `دوكر_كور_سليد_ينجين_سليد_ينجين` | `ddddocr.core.slide_engine.SlideEngine` | دالة |
| `دوكر_كور_سليد_ينجين_سليد_ينجين_بريديكت` | `ddddocr.core.slide_engine.SlideEngine.predict` | دالة |
| `دوكر_كور_سليد_ينجين_سليد_ينجين_سليد_طابق` | `ddddocr.core.slide_engine.SlideEngine.slide_match` | دالة |
| `دوكر_كور_سليد_ينجين_سليد_ينجين_سليد_كومباريسون` | `ddddocr.core.slide_engine.SlideEngine.slide_comparison` | دالة |
| `دوكر_كور_سليد_ينجين_سليد_ينجين_كلينوب` | `ddddocr.core.slide_engine.SlideEngine.cleanup` | دالة |
| `دوكر_كور_سليد_ينجين_سليد_ينجين_هل_ريدي` | `ddddocr.core.slide_engine.SlideEngine.is_ready` | دالة |
| `دوكر_كور_سليد_ينجين_سليد_ينجين_ينيتياليز` | `ddddocr.core.slide_engine.SlideEngine.initialize` | دالة |
| `دوكر_كور_وكر_ينجين_OCR_ينجين` | `ddddocr.core.ocr_engine.OCREngine` | دالة |
| `دوكر_كور_وكر_ينجين_OCR_ينجين_بريديكت` | `ddddocr.core.ocr_engine.OCREngine.predict` | دالة |
| `دوكر_كور_وكر_ينجين_OCR_ينجين_جلب_تشارسيت` | `ddddocr.core.ocr_engine.OCREngine.get_charset` | دالة |
| `دوكر_كور_وكر_ينجين_OCR_ينجين_ضبط_تشارسيت_مدى` | `ddddocr.core.ocr_engine.OCREngine.set_charset_range` | دالة |
| `دوكر_كور_وكر_ينجين_OCR_ينجين_ينيتياليز` | `ddddocr.core.ocr_engine.OCREngine.initialize` | دالة |
| `دوكر_كومبات_ف_1_د_وكر` | `ddddocr.compat.v1.DdddOcr` | دالة |
| `دوكر_كومبات_ف_1_د_وكر_جلب_تشارسيت` | `ddddocr.compat.v1.DdddOcr.get_charset` | دالة |
| `دوكر_كومبات_ف_1_د_وكر_جلب_موديل_معلومات` | `ddddocr.compat.v1.DdddOcr.get_model_info` | دالة |
| `دوكر_كومبات_ف_1_د_وكر_ديتيكتيون` | `ddddocr.compat.v1.DdddOcr.detection` | دالة |
| `دوكر_كومبات_ف_1_د_وكر_سليد_طابق` | `ddddocr.compat.v1.DdddOcr.slide_match` | دالة |
| `دوكر_كومبات_ف_1_د_وكر_سليد_كومباريسون` | `ddddocr.compat.v1.DdddOcr.slide_comparison` | دالة |
| `دوكر_كومبات_ف_1_د_وكر_سويتش_ديفيك` | `ddddocr.compat.v1.DdddOcr.switch_device` | دالة |
| `دوكر_كومبات_ف_1_د_وكر_ضبط_رانجيس` | `ddddocr.compat.v1.DdddOcr.set_ranges` | دالة |
| `دوكر_كومبات_ف_1_د_وكر_كلاسيفيكاتيون` | `ddddocr.compat.v1.DdddOcr.classification` | دالة |
| `دوكر_كومبات_ف_1_د_وكر_كلينوب` | `ddddocr.compat.v1.DdddOcr.cleanup` | دالة |
| `دوكر_موديلس_تشارسيت_ماناجير_تشارسيت_ماناجير` | `ddddocr.models.charset_manager.CharsetManager` | دالة |
| `دوكر_موديلس_تشارسيت_ماناجير_تشارسيت_ماناجير_امسح_رانجيس` | `ddddocr.models.charset_manager.CharsetManager.clear_ranges` | دالة |
| `دوكر_موديلس_تشارسيت_ماناجير_تشارسيت_ماناجير_جلب_تشارسيت` | `ddddocr.models.charset_manager.CharsetManager.get_charset` | دالة |
| `دوكر_موديلس_تشارسيت_ماناجير_تشارسيت_ماناجير_جلب_تشارسيت_حجم` | `ddddocr.models.charset_manager.CharsetManager.get_charset_size` | دالة |
| `دوكر_موديلس_تشارسيت_ماناجير_تشارسيت_ماناجير_جلب_تشارسيت_مدى` | `ddddocr.models.charset_manager.CharsetManager.get_charset_range` | دالة |
| `دوكر_موديلس_تشارسيت_ماناجير_تشارسيت_ماناجير_جلب_فاليد_ينديسيس` | `ddddocr.models.charset_manager.CharsetManager.get_valid_indices` | دالة |
| `دوكر_موديلس_تشارسيت_ماناجير_تشارسيت_ماناجير_جلب_مدى_حجم` | `ddddocr.models.charset_manager.CharsetManager.get_range_size` | دالة |
| `دوكر_موديلس_تشارسيت_ماناجير_تشارسيت_ماناجير_حرف_إلى_فهرس` | `ddddocr.models.charset_manager.CharsetManager.char_to_index` | دالة |
| `دوكر_موديلس_تشارسيت_ماناجير_تشارسيت_ماناجير_حمّل_افتراضي_تشارسيت` | `ddddocr.models.charset_manager.CharsetManager.load_default_charset` | دالة |
| `دوكر_موديلس_تشارسيت_ماناجير_تشارسيت_ماناجير_حمّل_كوستوم_تشارسيت` | `ddddocr.models.charset_manager.CharsetManager.load_custom_charset` | دالة |
| `دوكر_موديلس_تشارسيت_ماناجير_تشارسيت_ماناجير_صفّي_نص` | `ddddocr.models.charset_manager.CharsetManager.filter_text` | دالة |
| `دوكر_موديلس_تشارسيت_ماناجير_تشارسيت_ماناجير_ضبط_رانجيس` | `ddddocr.models.charset_manager.CharsetManager.set_ranges` | دالة |
| `دوكر_موديلس_تشارسيت_ماناجير_تشارسيت_ماناجير_فهرس_إلى_حرف` | `ddddocr.models.charset_manager.CharsetManager.index_to_char` | دالة |
| `دوكر_موديلس_تشارسيت_ماناجير_تشارسيت_ماناجير_هل_فاليد_حرف` | `ddddocr.models.charset_manager.CharsetManager.is_valid_char` | دالة |
| `دوكر_موديلس_موديل_لودير_موديل_لودير` | `ddddocr.models.model_loader.ModelLoader` | دالة |
| `دوكر_موديلس_موديل_لودير_موديل_لودير_جلب_افيلابل_بروفيديرس` | `ddddocr.models.model_loader.ModelLoader.get_available_providers` | دالة |
| `دوكر_موديلس_موديل_لودير_موديل_لودير_جلب_موديل_معلومات` | `ddddocr.models.model_loader.ModelLoader.get_model_info` | دالة |
| `دوكر_موديلس_موديل_لودير_موديل_لودير_حمّل_ديتيكتيون_موديل` | `ddddocr.models.model_loader.ModelLoader.load_detection_model` | دالة |
| `دوكر_موديلس_موديل_لودير_موديل_لودير_حمّل_كوستوم_موديل` | `ddddocr.models.model_loader.ModelLoader.load_custom_model` | دالة |
| `دوكر_موديلس_موديل_لودير_موديل_لودير_حمّل_موديل` | `ddddocr.models.model_loader.ModelLoader.load_model` | دالة |
| `دوكر_موديلس_موديل_لودير_موديل_لودير_حمّل_وكر_موديل` | `ddddocr.models.model_loader.ModelLoader.load_ocr_model` | دالة |
| `دوكر_موديلس_موديل_لودير_موديل_لودير_سويتش_بروفيدير` | `ddddocr.models.model_loader.ModelLoader.switch_provider` | دالة |
| `دوكر_موديلس_موديل_لودير_موديل_لودير_فاليدات_موديل_كومباتيبيليتي` | `ddddocr.models.model_loader.ModelLoader.validate_model_compatibility` | دالة |
| `دوكر_وتيلس_فاليداتورس_فاليدات_تشارسيت_مدى` | `ddddocr.utils.validators.validate_charset_range` | دالة |
| `دوكر_وتيلس_فاليداتورس_فاليدات_كولور_صفّي_بارامس` | `ddddocr.utils.validators.validate_color_filter_params` | دالة |
| `دوكر_وتيلس_فاليداتورس_فاليدات_موديل_إعداد` | `ddddocr.utils.validators.validate_model_config` | دالة |
| `دوكر_وتيلس_فاليداتورس_فاليدات_يماج_ينبوت` | `ddddocr.utils.validators.validate_image_input` | دالة |
| `دوكر_وتيلس_كومبات_أساس_64_إلى_يماج` | `ddddocr.utils.compat.base64_to_image` | دالة |
| `دوكر_وتيلس_كومبات_بنج_رجبا_بلاك_بريبروسيس` | `ddddocr.utils.compat.png_rgba_black_preprocess` | دالة |
| `دوكر_وتيلس_كومبات_جلب_يمج_أساس_64` | `ddddocr.utils.compat.get_img_base64` | دالة |
| `دوكر_وتيلس_كومبات_د_وكر_ينبوت_خطأ` | `ddddocr.utils.compat.DdddOcrInputError` | دالة |
| `دوكر_وتيلس_كومبات_نوع_خطأ` | `ddddocr.utils.compat.TypeError` | دالة |
| `دوكر_وتيلس_كومبات_ينفاليد_يماج_خطأ` | `ddddocr.utils.compat.InvalidImageError` | دالة |
| `دوكر_وتيلس_يكسيبتيونس_دوكر_خطأ` | `ddddocr.utils.exceptions.DDDDOCRError` | دالة |
| `دوكر_وتيلس_يكسيبتيونس_ساف_يمبورت_وبينكف` | `ddddocr.utils.exceptions.safe_import_opencv` | دالة |
| `دوكر_وتيلس_يكسيبتيونس_موديل_حمّل_خطأ` | `ddddocr.utils.exceptions.ModelLoadError` | دالة |
| `دوكر_وتيلس_يكسيبتيونس_نوع_خطأ` | `ddddocr.utils.exceptions.TypeError` | دالة |
| `دوكر_وتيلس_يكسيبتيونس_هاندل_وبينكف_يمبورت_خطأ` | `ddddocr.utils.exceptions.handle_opencv_import_error` | دالة |
| `دوكر_وتيلس_يكسيبتيونس_يماج_بروسيس_خطأ` | `ddddocr.utils.exceptions.ImageProcessError` | دالة |
| `دوكر_وتيلس_يماج_يو_أساس_64_إلى_يماج` | `ddddocr.utils.image_io.base64_to_image` | دالة |
| `دوكر_وتيلس_يماج_يو_بنج_رجبا_بلاك_بريبروسيس` | `ddddocr.utils.image_io.png_rgba_black_preprocess` | دالة |
| `دوكر_وتيلس_يماج_يو_جلب_يمج_أساس_64` | `ddddocr.utils.image_io.get_img_base64` | دالة |
| `دوكر_وتيلس_يماج_يو_حمّل_يماج_فروم_ينبوت` | `ddddocr.utils.image_io.load_image_from_input` | دالة |
| `دوكر_وتيلس_يماج_يو_نومبي_إلى_يماج` | `ddddocr.utils.image_io.numpy_to_image` | دالة |
| `دوكر_وتيلس_يماج_يو_يماج_إلى_نومبي` | `ddddocr.utils.image_io.image_to_numpy` | دالة |
| `دوكر_MAX_IMAGE_BYTES` | `ddddocr.MAX_IMAGE_BYTES` | ثابت |
| `دوكر_MAX_IMAGE_SIDE` | `ddddocr.MAX_IMAGE_SIDE` | ثابت |
| `دوكر_وتيلس_MAX_IMAGE_BYTES` | `ddddocr.utils.MAX_IMAGE_BYTES` | ثابت |
| `دوكر_وتيلس_MAX_IMAGE_SIDE` | `ddddocr.utils.MAX_IMAGE_SIDE` | ثابت |
| `دوكر_وتيلس_كومبات_MAX_IMAGE_BYTES` | `ddddocr.utils.compat.MAX_IMAGE_BYTES` | ثابت |
| `دوكر_وتيلس_كومبات_MAX_IMAGE_SIDE` | `ddddocr.utils.compat.MAX_IMAGE_SIDE` | ثابت |
