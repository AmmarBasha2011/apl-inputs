Last updated: 2026-12-07

# مكتبة inputs للغة APL

مكتبة inputs للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `inputs`.

## التثبيت

```
عمار مكتبة تحميل inputs
```

أو من داخل مشروعك:

```apl
استورد inputs
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `inputs`، فلازم تكون متسطبة:

```
pip install inputs
```

## الكلمات اللي بتضيفها

**111 عنصراً عربياً** (الدوال: 99، الثوابت: 12).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ينبوتس_KBDLL_هوك_ستروكت` | `inputs.KBDLLHookStruct` | دالة |
| `ينبوتس_LED` | `inputs.LED` | دالة |
| `ينبوتس_LED_أقصى_بريغتنيس` | `inputs.LED.max_brightness` | دالة |
| `ينبوتس_LED_ستاتوس` | `inputs.LED.status` | دالة |
| `ينبوتس_MSLL_هوك_ستروكت` | `inputs.MSLLHookStruct` | دالة |
| `ينبوتس_أساس_ليستينير` | `inputs.BaseListener` | دالة |
| `ينبوتس_أساس_ليستينير_إنشاء_يفينت_وبجيكت` | `inputs.BaseListener.create_event_object` | دالة |
| `ينبوتس_أساس_ليستينير_اكتب_إلى_بيب` | `inputs.BaseListener.write_to_pipe` | دالة |
| `ينبوتس_أساس_ليستينير_تزامن_ماركير` | `inputs.BaseListener.sync_marker` | دالة |
| `ينبوتس_أساس_ليستينير_جلب_تيميفال` | `inputs.BaseListener.get_timeval` | دالة |
| `ينبوتس_أساس_ليستينير_حدّث_تيميفال` | `inputs.BaseListener.update_timeval` | دالة |
| `ينبوتس_أساس_ليستينير_ونينستال_هاندل_ينبوت` | `inputs.BaseListener.uninstall_handle_input` | دالة |
| `ينبوتس_أساس_ليستينير_يمولات_ابس` | `inputs.BaseListener.emulate_abs` | دالة |
| `ينبوتس_أساس_ليستينير_يمولات_بريس` | `inputs.BaseListener.emulate_press` | دالة |
| `ينبوتس_أساس_ليستينير_يمولات_ريل` | `inputs.BaseListener.emulate_rel` | دالة |
| `ينبوتس_أساس_ليستينير_يمولات_كرر` | `inputs.BaseListener.emulate_repeat` | دالة |
| `ينبوتس_أساس_ليستينير_يمولات_وهيل` | `inputs.BaseListener.emulate_wheel` | دالة |
| `ينبوتس_أساس_ليستينير_ينستال_هاندل_ينبوت` | `inputs.BaseListener.install_handle_input` | دالة |
| `ينبوتس_اب_كيت_كيبورد_ليستينير` | `inputs.AppKitKeyboardListener` | دالة |
| `ينبوتس_اب_كيت_كيبورد_ليستينير_هاندل_ينبوت` | `inputs.AppKitKeyboardListener.handle_input` | دالة |
| `ينبوتس_اب_كيت_ماوس_أساس_ليستينير` | `inputs.AppKitMouseBaseListener` | دالة |
| `ينبوتس_اب_كيت_ماوس_أساس_ليستينير_هاندل_ابسولوت` | `inputs.AppKitMouseBaseListener.handle_absolute` | دالة |
| `ينبوتس_اب_كيت_ماوس_أساس_ليستينير_هاندل_بوتون` | `inputs.AppKitMouseBaseListener.handle_button` | دالة |
| `ينبوتس_اب_كيت_ماوس_أساس_ليستينير_هاندل_ريلاتيف` | `inputs.AppKitMouseBaseListener.handle_relative` | دالة |
| `ينبوتس_اب_كيت_ماوس_أساس_ليستينير_هاندل_سكرولوهيل` | `inputs.AppKitMouseBaseListener.handle_scrollwheel` | دالة |
| `ينبوتس_اب_كيت_ماوس_أساس_ليستينير_هاندل_ينبوت` | `inputs.AppKitMouseBaseListener.handle_input` | دالة |
| `ينبوتس_ابكيت_ماوس_بروسيس` | `inputs.appkit_mouse_process` | دالة |
| `ينبوتس_تأخير_اند_إيقاف` | `inputs.delay_and_stop` | دالة |
| `ينبوتس_تشونكس` | `inputs.chunks` | دالة |
| `ينبوتس_تكرار_ونباك` | `inputs.iter_unpack` | دالة |
| `ينبوتس_جام_حشو` | `inputs.GamePad` | دالة |
| `ينبوتس_جام_حشو_إنشاء_يفينت_وبجيكت` | `inputs.GamePad.create_event_object` | دالة |
| `ينبوتس_جام_حشو_جلب_رقم` | `inputs.GamePad.get_number` | دالة |
| `ينبوتس_جام_حشو_ضبط_فيبراتيون` | `inputs.GamePad.set_vibration` | دالة |
| `ينبوتس_جاميباد_LED` | `inputs.GamepadLED` | دالة |
| `ينبوتس_جلب_جاميباد` | `inputs.get_gamepad` | دالة |
| `ينبوتس_جلب_ماوس` | `inputs.get_mouse` | دالة |
| `ينبوتس_جلب_مفتاح` | `inputs.get_key` | دالة |
| `ينبوتس_ديفيك_ماناجير` | `inputs.DeviceManager` | دالة |
| `ينبوتس_ديفيك_ماناجير_جلب_تيبيكود` | `inputs.DeviceManager.get_typecode` | دالة |
| `ينبوتس_ديفيك_ماناجير_جلب_يفينت_نص` | `inputs.DeviceManager.get_event_string` | دالة |
| `ينبوتس_ديفيك_ماناجير_جلب_يفينت_نوع` | `inputs.DeviceManager.get_event_type` | دالة |
| `ينبوتس_ديفيك_ماناجير_ديتيكت_ميكروبيت` | `inputs.DeviceManager.detect_microbit` | دالة |
| `ينبوتس_راو_ينبوت_ديفيك_قائمة` | `inputs.RawInputDeviceList` | دالة |
| `ينبوتس_سيستيم_LED` | `inputs.SystemLED` | دالة |
| `ينبوتس_سيستيم_LED_عند` | `inputs.SystemLED.on` | دالة |
| `ينبوتس_سيستيم_LED_وف` | `inputs.SystemLED.off` | دالة |
| `ينبوتس_كسينبوت_جاميباد` | `inputs.XinputGamepad` | دالة |
| `ينبوتس_كسينبوت_حالة` | `inputs.XinputState` | دالة |
| `ينبوتس_كسينبوت_فيبراتيون` | `inputs.XinputVibration` | دالة |
| `ينبوتس_كوارتز_ماوس_أساس_ليستينير` | `inputs.QuartzMouseBaseListener` | دالة |
| `ينبوتس_كوارتز_ماوس_أساس_ليستينير_هاندل_ابسولوت` | `inputs.QuartzMouseBaseListener.handle_absolute` | دالة |
| `ينبوتس_كوارتز_ماوس_أساس_ليستينير_هاندل_بوتون` | `inputs.QuartzMouseBaseListener.handle_button` | دالة |
| `ينبوتس_كوارتز_ماوس_أساس_ليستينير_هاندل_ريلاتيف` | `inputs.QuartzMouseBaseListener.handle_relative` | دالة |
| `ينبوتس_كوارتز_ماوس_أساس_ليستينير_هاندل_سكرولوهيل` | `inputs.QuartzMouseBaseListener.handle_scrollwheel` | دالة |
| `ينبوتس_كوارتز_ماوس_أساس_ليستينير_هاندل_ينبوت` | `inputs.QuartzMouseBaseListener.handle_input` | دالة |
| `ينبوتس_كوارتز_ماوس_بروسيس` | `inputs.quartz_mouse_process` | دالة |
| `ينبوتس_كونفيرت_تيميفال` | `inputs.convert_timeval` | دالة |
| `ينبوتس_كيبورد` | `inputs.Keyboard` | دالة |
| `ينبوتس_كيبورد_بروسيس` | `inputs.keyboard_process` | دالة |
| `ينبوتس_ماك_كيبورد_بروسيس` | `inputs.mac_keyboard_process` | دالة |
| `ينبوتس_ماوس` | `inputs.Mouse` | دالة |
| `ينبوتس_ماوس_بروسيس` | `inputs.mouse_process` | دالة |
| `ينبوتس_ميغتي_ماوس` | `inputs.MightyMouse` | دالة |
| `ينبوتس_ميكرو_بيت_حشو` | `inputs.MicroBitPad` | دالة |
| `ينبوتس_ميكرو_بيت_حشو_ضبط_ديسبلي` | `inputs.MicroBitPad.set_display` | دالة |
| `ينبوتس_ميكرو_بيت_حشو_ضبط_فيبراتيون` | `inputs.MicroBitPad.set_vibration` | دالة |
| `ينبوتس_ميكرو_بيت_ليستينير` | `inputs.MicroBitListener` | دالة |
| `ينبوتس_ميكرو_بيت_ليستينير_تشيك_حالة` | `inputs.MicroBitListener.check_state` | دالة |
| `ينبوتس_ميكرو_بيت_ليستينير_ليستين` | `inputs.MicroBitListener.listen` | دالة |
| `ينبوتس_ميكرو_بيت_ليستينير_هاندل_ابس` | `inputs.MicroBitListener.handle_abs` | دالة |
| `ينبوتس_ميكرو_بيت_ليستينير_هاندل_جديد_يفينتس` | `inputs.MicroBitListener.handle_new_events` | دالة |
| `ينبوتس_ميكرو_بيت_ليستينير_هاندل_دباد` | `inputs.MicroBitListener.handle_dpad` | دالة |
| `ينبوتس_ميكرو_بيت_ليستينير_هاندل_ينبوت` | `inputs.MicroBitListener.handle_input` | دالة |
| `ينبوتس_ميكرو_بيت_ليستينير_ونينستال_هاندل_ينبوت` | `inputs.MicroBitListener.uninstall_handle_input` | دالة |
| `ينبوتس_ميكروبيت_بروسيس` | `inputs.microbit_process` | دالة |
| `ينبوتس_نو_ديفيك_مسار` | `inputs.NoDevicePath` | دالة |
| `ينبوتس_نوافذ_كيبورد_ليستينير` | `inputs.WindowsKeyboardListener` | دالة |
| `ينبوتس_نوافذ_كيبورد_ليستينير_جلب_فبتر` | `inputs.WindowsKeyboardListener.get_fptr` | دالة |
| `ينبوتس_نوافذ_كيبورد_ليستينير_ليستين` | `inputs.WindowsKeyboardListener.listen` | دالة |
| `ينبوتس_نوافذ_كيبورد_ليستينير_هاندل_ينبوت` | `inputs.WindowsKeyboardListener.handle_input` | دالة |
| `ينبوتس_نوافذ_كيبورد_ليستينير_ونينستال_هاندل_ينبوت` | `inputs.WindowsKeyboardListener.uninstall_handle_input` | دالة |
| `ينبوتس_نوافذ_كيبورد_ليستينير_ينستال_هاندل_ينبوت` | `inputs.WindowsKeyboardListener.install_handle_input` | دالة |
| `ينبوتس_نوافذ_ماوس_ليستينير` | `inputs.WindowsMouseListener` | دالة |
| `ينبوتس_نوافذ_ماوس_ليستينير_جلب_فبتر` | `inputs.WindowsMouseListener.get_fptr` | دالة |
| `ينبوتس_نوافذ_ماوس_ليستينير_ليستين` | `inputs.WindowsMouseListener.listen` | دالة |
| `ينبوتس_نوافذ_ماوس_ليستينير_هاندل_ينبوت` | `inputs.WindowsMouseListener.handle_input` | دالة |
| `ينبوتس_نوافذ_ماوس_ليستينير_ونينستال_هاندل_ينبوت` | `inputs.WindowsMouseListener.uninstall_handle_input` | دالة |
| `ينبوتس_نوافذ_ماوس_ليستينير_يمولات_ماوس` | `inputs.WindowsMouseListener.emulate_mouse` | دالة |
| `ينبوتس_نوافذ_ماوس_ليستينير_ينستال_هاندل_ينبوت` | `inputs.WindowsMouseListener.install_handle_input` | دالة |
| `ينبوتس_وثير_ديفيك` | `inputs.OtherDevice` | دالة |
| `ينبوتس_ونبلوجيد_خطأ` | `inputs.UnpluggedError` | دالة |
| `ينبوتس_ونكنون_يفينت_كود` | `inputs.UnknownEventCode` | دالة |
| `ينبوتس_ونكنون_يفينت_نوع` | `inputs.UnknownEventType` | دالة |
| `ينبوتس_ينبوت_ديفيك` | `inputs.InputDevice` | دالة |
| `ينبوتس_ينبوت_ديفيك_اقرأ` | `inputs.InputDevice.read` | دالة |
| `ينبوتس_ينبوت_ديفيك_جلب_حرف_اسم` | `inputs.InputDevice.get_char_name` | دالة |
| `ينبوتس_ينبوت_ديفيك_جلب_حرف_ديفيك_مسار` | `inputs.InputDevice.get_char_device_path` | دالة |
| `ينبوتس_ينبوت_يفينت` | `inputs.InputEvent` | دالة |
| `ينبوتس_EVENT_SIZE` | `inputs.EVENT_SIZE` | ثابت |
| `ينبوتس_EVENT_فورمات` | `inputs.EVENT_FORMAT` | ثابت |
| `ينبوتس_MAC` | `inputs.MAC` | ثابت |
| `ينبوتس_NIX` | `inputs.NIX` | ثابت |
| `ينبوتس_OLD` | `inputs.OLD` | ثابت |
| `ينبوتس_WIN` | `inputs.WIN` | ثابت |
| `ينبوتس_ابكيت_KB_PATH` | `inputs.APPKIT_KB_PATH` | ثابت |
| `ينبوتس_ابكيت_MOUSE_PATH` | `inputs.APPKIT_MOUSE_PATH` | ثابت |
| `ينبوتس_بيرميسيونس_ERROR_TEXT` | `inputs.PERMISSIONS_ERROR_TEXT` | ثابت |
| `ينبوتس_كسينبوت_ERROR_ديفيك_NOT_كونيكتيد` | `inputs.XINPUT_ERROR_DEVICE_NOT_CONNECTED` | ثابت |
| `ينبوتس_كسينبوت_ERROR_سوكسيس` | `inputs.XINPUT_ERROR_SUCCESS` | ثابت |
| `ينبوتس_كوارتز_MOUSE_PATH` | `inputs.QUARTZ_MOUSE_PATH` | ثابت |
