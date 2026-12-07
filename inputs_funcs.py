"""مولّد تلقائياً — مكتبة inputs لـ APL.

مكتبة inputs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية inputs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

INPUTS_FUNCS = {
    "ينبوتس_KBDLL_هوك_ستروكت": "inputs.KBDLLHookStruct",
    "ينبوتس_LED": "inputs.LED",
    "ينبوتس_LED_أقصى_بريغتنيس": "inputs.LED.max_brightness",
    "ينبوتس_LED_ستاتوس": "inputs.LED.status",
    "ينبوتس_MSLL_هوك_ستروكت": "inputs.MSLLHookStruct",
    "ينبوتس_أساس_ليستينير": "inputs.BaseListener",
    "ينبوتس_أساس_ليستينير_إنشاء_يفينت_وبجيكت": "inputs.BaseListener.create_event_object",
    "ينبوتس_أساس_ليستينير_اكتب_إلى_بيب": "inputs.BaseListener.write_to_pipe",
    "ينبوتس_أساس_ليستينير_تزامن_ماركير": "inputs.BaseListener.sync_marker",
    "ينبوتس_أساس_ليستينير_جلب_تيميفال": "inputs.BaseListener.get_timeval",
    "ينبوتس_أساس_ليستينير_حدّث_تيميفال": "inputs.BaseListener.update_timeval",
    "ينبوتس_أساس_ليستينير_ونينستال_هاندل_ينبوت": "inputs.BaseListener.uninstall_handle_input",
    "ينبوتس_أساس_ليستينير_يمولات_ابس": "inputs.BaseListener.emulate_abs",
    "ينبوتس_أساس_ليستينير_يمولات_بريس": "inputs.BaseListener.emulate_press",
    "ينبوتس_أساس_ليستينير_يمولات_ريل": "inputs.BaseListener.emulate_rel",
    "ينبوتس_أساس_ليستينير_يمولات_كرر": "inputs.BaseListener.emulate_repeat",
    "ينبوتس_أساس_ليستينير_يمولات_وهيل": "inputs.BaseListener.emulate_wheel",
    "ينبوتس_أساس_ليستينير_ينستال_هاندل_ينبوت": "inputs.BaseListener.install_handle_input",
    "ينبوتس_اب_كيت_كيبورد_ليستينير": "inputs.AppKitKeyboardListener",
    "ينبوتس_اب_كيت_كيبورد_ليستينير_هاندل_ينبوت": "inputs.AppKitKeyboardListener.handle_input",
    "ينبوتس_اب_كيت_ماوس_أساس_ليستينير": "inputs.AppKitMouseBaseListener",
    "ينبوتس_اب_كيت_ماوس_أساس_ليستينير_هاندل_ابسولوت": "inputs.AppKitMouseBaseListener.handle_absolute",
    "ينبوتس_اب_كيت_ماوس_أساس_ليستينير_هاندل_بوتون": "inputs.AppKitMouseBaseListener.handle_button",
    "ينبوتس_اب_كيت_ماوس_أساس_ليستينير_هاندل_ريلاتيف": "inputs.AppKitMouseBaseListener.handle_relative",
    "ينبوتس_اب_كيت_ماوس_أساس_ليستينير_هاندل_سكرولوهيل": "inputs.AppKitMouseBaseListener.handle_scrollwheel",
    "ينبوتس_اب_كيت_ماوس_أساس_ليستينير_هاندل_ينبوت": "inputs.AppKitMouseBaseListener.handle_input",
    "ينبوتس_ابكيت_ماوس_بروسيس": "inputs.appkit_mouse_process",
    "ينبوتس_تأخير_اند_إيقاف": "inputs.delay_and_stop",
    "ينبوتس_تشونكس": "inputs.chunks",
    "ينبوتس_تكرار_ونباك": "inputs.iter_unpack",
    "ينبوتس_جام_حشو": "inputs.GamePad",
    "ينبوتس_جام_حشو_إنشاء_يفينت_وبجيكت": "inputs.GamePad.create_event_object",
    "ينبوتس_جام_حشو_جلب_رقم": "inputs.GamePad.get_number",
    "ينبوتس_جام_حشو_ضبط_فيبراتيون": "inputs.GamePad.set_vibration",
    "ينبوتس_جاميباد_LED": "inputs.GamepadLED",
    "ينبوتس_جلب_جاميباد": "inputs.get_gamepad",
    "ينبوتس_جلب_ماوس": "inputs.get_mouse",
    "ينبوتس_جلب_مفتاح": "inputs.get_key",
    "ينبوتس_ديفيك_ماناجير": "inputs.DeviceManager",
    "ينبوتس_ديفيك_ماناجير_جلب_تيبيكود": "inputs.DeviceManager.get_typecode",
    "ينبوتس_ديفيك_ماناجير_جلب_يفينت_نص": "inputs.DeviceManager.get_event_string",
    "ينبوتس_ديفيك_ماناجير_جلب_يفينت_نوع": "inputs.DeviceManager.get_event_type",
    "ينبوتس_ديفيك_ماناجير_ديتيكت_ميكروبيت": "inputs.DeviceManager.detect_microbit",
    "ينبوتس_راو_ينبوت_ديفيك_قائمة": "inputs.RawInputDeviceList",
    "ينبوتس_سيستيم_LED": "inputs.SystemLED",
    "ينبوتس_سيستيم_LED_عند": "inputs.SystemLED.on",
    "ينبوتس_سيستيم_LED_وف": "inputs.SystemLED.off",
    "ينبوتس_كسينبوت_جاميباد": "inputs.XinputGamepad",
    "ينبوتس_كسينبوت_حالة": "inputs.XinputState",
    "ينبوتس_كسينبوت_فيبراتيون": "inputs.XinputVibration",
    "ينبوتس_كوارتز_ماوس_أساس_ليستينير": "inputs.QuartzMouseBaseListener",
    "ينبوتس_كوارتز_ماوس_أساس_ليستينير_هاندل_ابسولوت": "inputs.QuartzMouseBaseListener.handle_absolute",
    "ينبوتس_كوارتز_ماوس_أساس_ليستينير_هاندل_بوتون": "inputs.QuartzMouseBaseListener.handle_button",
    "ينبوتس_كوارتز_ماوس_أساس_ليستينير_هاندل_ريلاتيف": "inputs.QuartzMouseBaseListener.handle_relative",
    "ينبوتس_كوارتز_ماوس_أساس_ليستينير_هاندل_سكرولوهيل": "inputs.QuartzMouseBaseListener.handle_scrollwheel",
    "ينبوتس_كوارتز_ماوس_أساس_ليستينير_هاندل_ينبوت": "inputs.QuartzMouseBaseListener.handle_input",
    "ينبوتس_كوارتز_ماوس_بروسيس": "inputs.quartz_mouse_process",
    "ينبوتس_كونفيرت_تيميفال": "inputs.convert_timeval",
    "ينبوتس_كيبورد": "inputs.Keyboard",
    "ينبوتس_كيبورد_بروسيس": "inputs.keyboard_process",
    "ينبوتس_ماك_كيبورد_بروسيس": "inputs.mac_keyboard_process",
    "ينبوتس_ماوس": "inputs.Mouse",
    "ينبوتس_ماوس_بروسيس": "inputs.mouse_process",
    "ينبوتس_ميغتي_ماوس": "inputs.MightyMouse",
    "ينبوتس_ميكرو_بيت_حشو": "inputs.MicroBitPad",
    "ينبوتس_ميكرو_بيت_حشو_ضبط_ديسبلي": "inputs.MicroBitPad.set_display",
    "ينبوتس_ميكرو_بيت_حشو_ضبط_فيبراتيون": "inputs.MicroBitPad.set_vibration",
    "ينبوتس_ميكرو_بيت_ليستينير": "inputs.MicroBitListener",
    "ينبوتس_ميكرو_بيت_ليستينير_تشيك_حالة": "inputs.MicroBitListener.check_state",
    "ينبوتس_ميكرو_بيت_ليستينير_ليستين": "inputs.MicroBitListener.listen",
    "ينبوتس_ميكرو_بيت_ليستينير_هاندل_ابس": "inputs.MicroBitListener.handle_abs",
    "ينبوتس_ميكرو_بيت_ليستينير_هاندل_جديد_يفينتس": "inputs.MicroBitListener.handle_new_events",
    "ينبوتس_ميكرو_بيت_ليستينير_هاندل_دباد": "inputs.MicroBitListener.handle_dpad",
    "ينبوتس_ميكرو_بيت_ليستينير_هاندل_ينبوت": "inputs.MicroBitListener.handle_input",
    "ينبوتس_ميكرو_بيت_ليستينير_ونينستال_هاندل_ينبوت": "inputs.MicroBitListener.uninstall_handle_input",
    "ينبوتس_ميكروبيت_بروسيس": "inputs.microbit_process",
    "ينبوتس_نو_ديفيك_مسار": "inputs.NoDevicePath",
    "ينبوتس_نوافذ_كيبورد_ليستينير": "inputs.WindowsKeyboardListener",
    "ينبوتس_نوافذ_كيبورد_ليستينير_جلب_فبتر": "inputs.WindowsKeyboardListener.get_fptr",
    "ينبوتس_نوافذ_كيبورد_ليستينير_ليستين": "inputs.WindowsKeyboardListener.listen",
    "ينبوتس_نوافذ_كيبورد_ليستينير_هاندل_ينبوت": "inputs.WindowsKeyboardListener.handle_input",
    "ينبوتس_نوافذ_كيبورد_ليستينير_ونينستال_هاندل_ينبوت": "inputs.WindowsKeyboardListener.uninstall_handle_input",
    "ينبوتس_نوافذ_كيبورد_ليستينير_ينستال_هاندل_ينبوت": "inputs.WindowsKeyboardListener.install_handle_input",
    "ينبوتس_نوافذ_ماوس_ليستينير": "inputs.WindowsMouseListener",
    "ينبوتس_نوافذ_ماوس_ليستينير_جلب_فبتر": "inputs.WindowsMouseListener.get_fptr",
    "ينبوتس_نوافذ_ماوس_ليستينير_ليستين": "inputs.WindowsMouseListener.listen",
    "ينبوتس_نوافذ_ماوس_ليستينير_هاندل_ينبوت": "inputs.WindowsMouseListener.handle_input",
    "ينبوتس_نوافذ_ماوس_ليستينير_ونينستال_هاندل_ينبوت": "inputs.WindowsMouseListener.uninstall_handle_input",
    "ينبوتس_نوافذ_ماوس_ليستينير_يمولات_ماوس": "inputs.WindowsMouseListener.emulate_mouse",
    "ينبوتس_نوافذ_ماوس_ليستينير_ينستال_هاندل_ينبوت": "inputs.WindowsMouseListener.install_handle_input",
    "ينبوتس_وثير_ديفيك": "inputs.OtherDevice",
    "ينبوتس_ونبلوجيد_خطأ": "inputs.UnpluggedError",
    "ينبوتس_ونكنون_يفينت_كود": "inputs.UnknownEventCode",
    "ينبوتس_ونكنون_يفينت_نوع": "inputs.UnknownEventType",
    "ينبوتس_ينبوت_ديفيك": "inputs.InputDevice",
    "ينبوتس_ينبوت_ديفيك_اقرأ": "inputs.InputDevice.read",
    "ينبوتس_ينبوت_ديفيك_جلب_حرف_اسم": "inputs.InputDevice.get_char_name",
    "ينبوتس_ينبوت_ديفيك_جلب_حرف_ديفيك_مسار": "inputs.InputDevice.get_char_device_path",
    "ينبوتس_ينبوت_يفينت": "inputs.InputEvent",
}

INPUTS_CONSTS = {
    "ينبوتس_EVENT_SIZE": "inputs.EVENT_SIZE",
    "ينبوتس_EVENT_فورمات": "inputs.EVENT_FORMAT",
    "ينبوتس_MAC": "inputs.MAC",
    "ينبوتس_NIX": "inputs.NIX",
    "ينبوتس_OLD": "inputs.OLD",
    "ينبوتس_WIN": "inputs.WIN",
    "ينبوتس_ابكيت_KB_PATH": "inputs.APPKIT_KB_PATH",
    "ينبوتس_ابكيت_MOUSE_PATH": "inputs.APPKIT_MOUSE_PATH",
    "ينبوتس_بيرميسيونس_ERROR_TEXT": "inputs.PERMISSIONS_ERROR_TEXT",
    "ينبوتس_كسينبوت_ERROR_ديفيك_NOT_كونيكتيد": "inputs.XINPUT_ERROR_DEVICE_NOT_CONNECTED",
    "ينبوتس_كسينبوت_ERROR_سوكسيس": "inputs.XINPUT_ERROR_SUCCESS",
    "ينبوتس_كوارتز_MOUSE_PATH": "inputs.QUARTZ_MOUSE_PATH",
}

IMPORT_MODULES = ['inputs']
IMPORT_CHECK = r"(?<![\w.])(?:inputs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

INPUTS_HELP = [
    "# inputs - مكتبة inputs للغة APL",
]

_INPUTS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _inputs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in INPUTS_CONSTS:
        return INPUTS_CONSTS[word]
    if word in INPUTS_FUNCS:
        return INPUTS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def INPUTS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _INPUTS_TOKEN.sub(_inputs_replace, text)
