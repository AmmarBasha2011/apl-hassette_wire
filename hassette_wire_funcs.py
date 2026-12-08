"""مولّد تلقائياً — مكتبة hassette_wire لـ APL.

مكتبة hassette_wire للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hassette_wire، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HASSETTE_WIRE_FUNCS = {
    "هاسيت_وير_إعداد_إعداد_ستشيما_ريسبونس": "hassette_wire.config.ConfigSchemaResponse",
    "هاسيت_وير_ابس_اب_إعداد_ريسبونس": "hassette_wire.apps.AppConfigResponse",
    "هاسيت_وير_ابس_اب_ساورك": "hassette_wire.apps.AppSource",
    "هاسيت_وير_ابس_اب_سوماري": "hassette_wire.apps.AppSummary",
    "هاسيت_وير_ابس_اب_قائمة_ريسبونس": "hassette_wire.apps.AppListResponse",
    "هاسيت_وير_ابس_اب_ينستانك": "hassette_wire.apps.AppInstance",
    "هاسيت_وير_ابس_اكتيون_ريسبونس": "hassette_wire.apps.ActionResponse",
    "هاسيت_وير_ابس_ديبوج_كابتور_ريسبونس": "hassette_wire.apps.DebugCaptureResponse",
    "هاسيت_وير_ابس_ديبوج_كابتور_ريكويست": "hassette_wire.apps.DebugCaptureRequest",
    "هاسيت_وير_ابس_ديكلاريد_ينتيتي": "hassette_wire.apps.DeclaredEntity",
    "هاسيت_وير_ابس_نيدس_ريستارت": "hassette_wire.apps.NeedsRestart",
    "هاسيت_وير_ابس_ينتيتي_كوماند_ريسبونس": "hassette_wire.apps.EntityCommandResponse",
    "هاسيت_وير_ابس_ينستانك_اوتكوم": "hassette_wire.apps.InstanceOutcome",
    "هاسيت_وير_ابس_ينستانك_ديبوج_كابتور": "hassette_wire.apps.InstanceDebugCapture",
    "هاسيت_وير_اوث_سيسيون_ريسبونس": "hassette_wire.auth.SessionResponse",
    "هاسيت_وير_اوث_سيسيون_ريكويست": "hassette_wire.auth.SessionRequest",
    "هاسيت_وير_بروبليمس_بروبليم_ديتيل": "hassette_wire.problems.ProblemDetail",
    "هاسيت_وير_بروبليمس_بروبليم_كود": "hassette_wire.problems.ProblemCode",
    "هاسيت_وير_بلوكينج_بلوكينج_فرام_ريف": "hassette_wire.blocking.BlockingFrameRef",
    "هاسيت_وير_بلوكينج_بلوكينج_فيندينج": "hassette_wire.blocking.BlockingFinding",
    "هاسيت_وير_بلوكينج_بلوكينج_فيندينجس_ريسبونس": "hassette_wire.blocking.BlockingFindingsResponse",
    "هاسيت_وير_بلوكينج_بلوكينج_هاندلير_ريف": "hassette_wire.blocking.BlockingHandlerRef",
    "هاسيت_وير_بلوكينج_بلوكينج_ينستانك_ريف": "hassette_wire.blocking.BlockingInstanceRef",
    "هاسيت_وير_بلوكينج_ستاك_فرام": "hassette_wire.blocking.StackFrame",
    "هاسيت_وير_بلوكينج_وناتريبوتيد_بلوكينج_ريسبونس": "hassette_wire.blocking.UnattributedBlockingResponse",
    "هاسيت_وير_بلوكينج_وناتريبوتيد_ستال": "hassette_wire.blocking.UnattributedStall",
    "هاسيت_وير_تيليميتري_آخر_خطأ": "hassette_wire.telemetry.LastError",
    "هاسيت_وير_تيليميتري_آخر_خطأ_نتيجة": "hassette_wire.telemetry.LastErrorResult",
    "هاسيت_وير_تيليميتري_اب_اكتيفيتي": "hassette_wire.telemetry.AppActivity",
    "هاسيت_وير_تيليميتري_اب_اكتيفيتي_إحصاءات": "hassette_wire.telemetry.AppActivityStats",
    "هاسيت_وير_تيليميتري_اب_جريد_ريسبونس": "hassette_wire.telemetry.AppGridResponse",
    "هاسيت_وير_تيليميتري_اب_جريد_ينتري": "hassette_wire.telemetry.AppGridEntry",
    "هاسيت_وير_تيليميتري_اب_هيلث": "hassette_wire.telemetry.AppHealth",
    "هاسيت_وير_تيليميتري_ابي_اكتب": "hassette_wire.telemetry.ApiWrite",
    "هاسيت_وير_تيليميتري_اكتيفيتي_بوكيت": "hassette_wire.telemetry.ActivityBucket",
    "هاسيت_وير_تيليميتري_اكتيفيتي_فيد_ينتري": "hassette_wire.telemetry.ActivityFeedEntry",
    "هاسيت_وير_تيليميتري_تيليميتري_ستاتوس_ريسبونس": "hassette_wire.telemetry.TelemetryStatusResponse",
    "هاسيت_وير_تيليميتري_جوب_تريجير_ريسبونس": "hassette_wire.telemetry.JobTriggerResponse",
    "هاسيت_وير_تيليميتري_جوب_سوماري": "hassette_wire.telemetry.JobSummary",
    "هاسيت_وير_تيليميتري_ريكويستيد_اكتيفيتي_أجزاء": "hassette_wire.telemetry.requested_activity_parts",
    "هاسيت_وير_تيليميتري_كاوسينج_اكتب": "hassette_wire.telemetry.CausingWrite",
    "هاسيت_وير_تيليميتري_ليستينير_سوماري": "hassette_wire.telemetry.ListenerSummary",
    "هاسيت_وير_تيليميتري_ليستينير_ميس": "hassette_wire.telemetry.ListenerMiss",
    "هاسيت_وير_تيليميتري_يكسيكوتيون": "hassette_wire.telemetry.Execution",
    "هاسيت_وير_تيليميتري_يكسيكوتيون_تريجير": "hassette_wire.telemetry.ExecutionTrigger",
    "هاسيت_وير_كلي_فورمات_كلي_فورمات": "hassette_wire.cli_format.CliFormat",
    "هاسيت_وير_لوجس_سجل_ليفيل_ريسبونس": "hassette_wire.logs.LogLevelResponse",
    "هاسيت_وير_لوجس_سجل_ليفيل_ريكويست": "hassette_wire.logs.LogLevelRequest",
    "هاسيت_وير_لوجس_سجل_ينتري": "hassette_wire.logs.LogEntry",
    "هاسيت_وير_لوجس_يكسيكوتيون_ديتيل_ريسبونس": "hassette_wire.logs.ExecutionDetailResponse",
    "هاسيت_وير_لينينت_سيرياليز_افتح_قيمة": "hassette_wire.lenient.serialize_open_value",
    "هاسيت_وير_لينينت_فوكابولاري_من": "hassette_wire.lenient.vocabulary_of",
    "هاسيت_وير_لينينت_كنون_ارم": "hassette_wire.lenient.known_arm",
    "هاسيت_وير_لينينت_لينينت_قيمة": "hassette_wire.lenient.LenientValue",
    "هاسيت_وير_لينينت_ماك_فاليداتور": "hassette_wire.lenient.make_validator",
    "هاسيت_وير_لينينت_هل_لينينت": "hassette_wire.lenient.is_lenient",
    "هاسيت_وير_لينينت_ونكنون_قيمة": "hassette_wire.lenient.UnknownValue",
    "هاسيت_وير_هيلث_بوت_يسوي": "hassette_wire.health.BootIssue",
    "هاسيت_وير_هيلث_ريدينيس_ريسبونس": "hassette_wire.health.ReadinessResponse",
    "هاسيت_وير_هيلث_سيرفيك_معلومات": "hassette_wire.health.ServiceInfo",
    "هاسيت_وير_هيلث_سيستيم_ستاتوس_ريسبونس": "hassette_wire.health.SystemStatusResponse",
    "هاسيت_وير_هيلث_ليفينيس_ريسبونس": "hassette_wire.health.LivenessResponse",
    "هاسيت_وير_وس_اب_ستاتوس_تشانجيد_بيانات": "hassette_wire.ws.AppStatusChangedData",
    "هاسيت_وير_وس_اب_ستاتوس_تشانجيد_وس_ميساج": "hassette_wire.ws.AppStatusChangedWsMessage",
    "هاسيت_وير_وس_ابس_تشانجيد_بيانات": "hassette_wire.ws.AppsChangedData",
    "هاسيت_وير_وس_ابس_تشانجيد_وس_ميساج": "hassette_wire.ws.AppsChangedWsMessage",
    "هاسيت_وير_وس_سجل_هينت_وس_ميساج": "hassette_wire.ws.LogHintWsMessage",
    "هاسيت_وير_وس_سيرفيك_ستاتوس_بيانات": "hassette_wire.ws.ServiceStatusData",
    "هاسيت_وير_وس_سيرفيك_ستاتوس_وس_ميساج": "hassette_wire.ws.ServiceStatusWsMessage",
    "هاسيت_وير_وس_كونيكتيد_بيانات": "hassette_wire.ws.ConnectedData",
    "هاسيت_وير_وس_كونيكتيد_وس_ميساج": "hassette_wire.ws.ConnectedWsMessage",
    "هاسيت_وير_وس_كونيكتيفيتي_بيانات": "hassette_wire.ws.ConnectivityData",
    "هاسيت_وير_وس_كونيكتيفيتي_وس_ميساج": "hassette_wire.ws.ConnectivityWsMessage",
    "هاسيت_وير_وس_يكسيكوتيون_كومبليتيد_بيانات": "hassette_wire.ws.ExecutionCompletedData",
    "هاسيت_وير_وس_يكسيكوتيون_كومبليتيد_وس_ميساج": "hassette_wire.ws.ExecutionCompletedWsMessage",
    "هاسيت_وير_وس_ينتيتي_حالة_تشانجيد_بيانات": "hassette_wire.ws.EntityStateChangedData",
    "هاسيت_وير_وس_ينتيتي_حالة_تشانجيد_وس_ميساج": "hassette_wire.ws.EntityStateChangedWsMessage",
    "هاسيت_وير_ينومس_اب_ستاتوس": "hassette_wire.enums.AppStatus",
    "هاسيت_وير_ينومس_باكبريسور_بوليسي": "hassette_wire.enums.BackpressurePolicy",
    "هاسيت_وير_ينومس_ريساورك_ستاتوس": "hassette_wire.enums.ResourceStatus",
    "هاسيت_وير_ينومس_ستشيدول_ستاتوس": "hassette_wire.enums.ScheduleStatus",
    "هاسيت_وير_ينومس_ستشيدول_ستاتوس_ريسون": "hassette_wire.enums.ScheduleStatusReason",
    "هاسيت_وير_ينومس_يكسيكوتيون_ستاتوس": "hassette_wire.enums.ExecutionStatus",
    "هاسيت_وير_ينومس_يكسيكوتيون_نمط": "hassette_wire.enums.ExecutionMode",
}

HASSETTE_WIRE_CONSTS = {
    "هاسيت_وير_API_ستشيما_فيرسيون": "hassette_wire.API_SCHEMA_VERSION",
    "هاسيت_وير_MAX_سيسيون_TOKEN_طول": "hassette_wire.MAX_SESSION_TOKEN_LENGTH",
    "هاسيت_وير_اوث_MAX_سيسيون_TOKEN_طول": "hassette_wire.auth.MAX_SESSION_TOKEN_LENGTH",
    "هاسيت_وير_بروبليمس_بروبليم_كود_APP_NOT_FOUND": "hassette_wire.problems.ProblemCode.APP_NOT_FOUND",
    "هاسيت_وير_بروبليمس_بروبليم_كود_APP_بلوكيد": "hassette_wire.problems.ProblemCode.APP_BLOCKED",
    "هاسيت_وير_بروبليمس_بروبليم_كود_BODY_TOO_LARGE": "hassette_wire.problems.ProblemCode.BODY_TOO_LARGE",
    "هاسيت_وير_بروبليمس_بروبليم_كود_HTTP_ERROR": "hassette_wire.problems.ProblemCode.HTTP_ERROR",
    "هاسيت_وير_بروبليمس_بروبليم_كود_JOB_NOT_ريجيستيريد": "hassette_wire.problems.ProblemCode.JOB_NOT_REGISTERED",
    "هاسيت_وير_بروبليمس_بروبليم_كود_NEEDS_ريستارت": "hassette_wire.problems.ProblemCode.NEEDS_RESTART",
    "هاسيت_وير_بروبليمس_بروبليم_كود_NOT_FOUND": "hassette_wire.problems.ProblemCode.NOT_FOUND",
    "هاسيت_وير_بروبليمس_بروبليم_كود_NOT_اوثينتيكاتيد": "hassette_wire.problems.ProblemCode.NOT_AUTHENTICATED",
    "هاسيت_وير_بروبليمس_بروبليم_كود_PATH_ترافيرسال": "hassette_wire.problems.ProblemCode.PATH_TRAVERSAL",
    "هاسيت_وير_بروبليمس_بروبليم_كود_اكتيون_IN_بروجريس": "hassette_wire.problems.ProblemCode.ACTION_IN_PROGRESS",
    "هاسيت_وير_بروبليمس_بروبليم_كود_اكتيون_فيليد": "hassette_wire.problems.ProblemCode.ACTION_FAILED",
    "هاسيت_وير_بروبليمس_بروبليم_كود_بوتستراب_NOT_ريليسيد": "hassette_wire.problems.ProblemCode.BOOTSTRAP_NOT_RELEASED",
    "هاسيت_وير_بروبليمس_بروبليم_كود_تيليميتري_ونافيلابل": "hassette_wire.problems.ProblemCode.TELEMETRY_UNAVAILABLE",
    "هاسيت_وير_بروبليمس_بروبليم_كود_ساورك_NOT_FOUND": "hassette_wire.problems.ProblemCode.SOURCE_NOT_FOUND",
    "هاسيت_وير_بروبليمس_بروبليم_كود_ساورك_ونافيلابل": "hassette_wire.problems.ProblemCode.SOURCE_UNAVAILABLE",
    "هاسيت_وير_بروبليمس_بروبليم_كود_فاليداتيون_فيليد": "hassette_wire.problems.ProblemCode.VALIDATION_FAILED",
    "هاسيت_وير_بروبليمس_بروبليم_كود_ميثود_NOT_الويد": "hassette_wire.problems.ProblemCode.METHOD_NOT_ALLOWED",
    "هاسيت_وير_بروبليمس_بروبليم_كود_ينتيتي_NOT_ديكلاريد": "hassette_wire.problems.ProblemCode.ENTITY_NOT_DECLARED",
    "هاسيت_وير_بروبليمس_بروبليم_كود_ينتيرنال_ERROR": "hassette_wire.problems.ProblemCode.INTERNAL_ERROR",
    "هاسيت_وير_بروبليمس_بروبليم_كود_ينستانك_NOT_FOUND": "hassette_wire.problems.ProblemCode.INSTANCE_NOT_FOUND",
    "هاسيت_وير_بروبليمس_بروبليم_كود_ينستانك_NOT_رونينج": "hassette_wire.problems.ProblemCode.INSTANCE_NOT_RUNNING",
    "هاسيت_وير_بروبليمس_بروبليم_كود_ينفاليد_APP_KEY": "hassette_wire.problems.ProblemCode.INVALID_APP_KEY",
    "هاسيت_وير_بروبليمس_بروبليم_كود_ينفاليد_TOKEN": "hassette_wire.problems.ProblemCode.INVALID_TOKEN",
    "هاسيت_وير_هيلث_API_ستشيما_فيرسيون": "hassette_wire.health.API_SCHEMA_VERSION",
    "هاسيت_وير_ينومس_اب_ستاتوس_بلوكيد": "hassette_wire.enums.AppStatus.BLOCKED",
    "هاسيت_وير_ينومس_اب_ستاتوس_ديجراديد": "hassette_wire.enums.AppStatus.DEGRADED",
    "هاسيت_وير_ينومس_اب_ستاتوس_ديسابليد": "hassette_wire.enums.AppStatus.DISABLED",
    "هاسيت_وير_ينومس_اب_ستاتوس_رونينج": "hassette_wire.enums.AppStatus.RUNNING",
    "هاسيت_وير_ينومس_اب_ستاتوس_ستارتينج": "hassette_wire.enums.AppStatus.STARTING",
    "هاسيت_وير_ينومس_اب_ستاتوس_ستوبيد": "hassette_wire.enums.AppStatus.STOPPED",
    "هاسيت_وير_ينومس_اب_ستاتوس_ستوبينج": "hassette_wire.enums.AppStatus.STOPPING",
    "هاسيت_وير_ينومس_اب_ستاتوس_فيليد": "hassette_wire.enums.AppStatus.FAILED",
    "هاسيت_وير_ينومس_باكبريسور_بوليسي_BLOCK": "hassette_wire.enums.BackpressurePolicy.BLOCK",
    "هاسيت_وير_ينومس_باكبريسور_بوليسي_DROP_نيويست": "hassette_wire.enums.BackpressurePolicy.DROP_NEWEST",
    "هاسيت_وير_ينومس_ريساورك_ستاتوس_NOT_ستارتيد": "hassette_wire.enums.ResourceStatus.NOT_STARTED",
    "هاسيت_وير_ينومس_ريساورك_ستاتوس_رونينج": "hassette_wire.enums.ResourceStatus.RUNNING",
    "هاسيت_وير_ينومس_ريساورك_ستاتوس_ستارتينج": "hassette_wire.enums.ResourceStatus.STARTING",
    "هاسيت_وير_ينومس_ريساورك_ستاتوس_ستوبيد": "hassette_wire.enums.ResourceStatus.STOPPED",
    "هاسيت_وير_ينومس_ريساورك_ستاتوس_ستوبينج": "hassette_wire.enums.ResourceStatus.STOPPING",
    "هاسيت_وير_ينومس_ريساورك_ستاتوس_فيليد": "hassette_wire.enums.ResourceStatus.FAILED",
    "هاسيت_وير_ينومس_ريساورك_ستاتوس_كراشيد": "hassette_wire.enums.ResourceStatus.CRASHED",
    "هاسيت_وير_ينومس_ستشيدول_ستاتوس_ريسون_تريجير_ERROR": "hassette_wire.enums.ScheduleStatusReason.TRIGGER_ERROR",
    "هاسيت_وير_ينومس_ستشيدول_ستاتوس_ريسون_ليجاسي_ونكنون": "hassette_wire.enums.ScheduleStatusReason.LEGACY_UNKNOWN",
    "هاسيت_وير_ينومس_ستشيدول_ستاتوس_ستشيدوليد": "hassette_wire.enums.ScheduleStatus.SCHEDULED",
    "هاسيت_وير_ينومس_ستشيدول_ستاتوس_كومبليتيد": "hassette_wire.enums.ScheduleStatus.COMPLETED",
    "هاسيت_وير_ينومس_ستشيدول_ستاتوس_مانوال": "hassette_wire.enums.ScheduleStatus.MANUAL",
    "هاسيت_وير_ينومس_ستشيدول_ستاتوس_ويتينج": "hassette_wire.enums.ScheduleStatus.WAITING",
    "هاسيت_وير_ينومس_يكسيكوتيون_ستاتوس_ERROR": "hassette_wire.enums.ExecutionStatus.ERROR",
    "هاسيت_وير_ينومس_يكسيكوتيون_ستاتوس_TIMED_OUT": "hassette_wire.enums.ExecutionStatus.TIMED_OUT",
    "هاسيت_وير_ينومس_يكسيكوتيون_ستاتوس_سكيبيد": "hassette_wire.enums.ExecutionStatus.SKIPPED",
    "هاسيت_وير_ينومس_يكسيكوتيون_ستاتوس_سوكسيس": "hassette_wire.enums.ExecutionStatus.SUCCESS",
    "هاسيت_وير_ينومس_يكسيكوتيون_ستاتوس_كانسيليد": "hassette_wire.enums.ExecutionStatus.CANCELLED",
    "هاسيت_وير_ينومس_يكسيكوتيون_نمط_باراليل": "hassette_wire.enums.ExecutionMode.PARALLEL",
    "هاسيت_وير_ينومس_يكسيكوتيون_نمط_ريستارت": "hassette_wire.enums.ExecutionMode.RESTART",
    "هاسيت_وير_ينومس_يكسيكوتيون_نمط_سينجل": "hassette_wire.enums.ExecutionMode.SINGLE",
    "هاسيت_وير_ينومس_يكسيكوتيون_نمط_كويويد": "hassette_wire.enums.ExecutionMode.QUEUED",
}

IMPORT_MODULES = ['hassette_wire', 'hassette_wire.apps', 'hassette_wire.auth', 'hassette_wire.blocking', 'hassette_wire.cli_format', 'hassette_wire.config', 'hassette_wire.enums', 'hassette_wire.health', 'hassette_wire.lenient', 'hassette_wire.logs', 'hassette_wire.problems', 'hassette_wire.telemetry', 'hassette_wire.ws']
IMPORT_CHECK = r"(?<![\w.])(?:hassette_wire)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HASSETTE_WIRE_HELP = [
    "# hassette_wire - مكتبة hassette_wire للغة APL",
]

_HASSETTE_WIRE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hassette_wire_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HASSETTE_WIRE_CONSTS:
        return HASSETTE_WIRE_CONSTS[word]
    if word in HASSETTE_WIRE_FUNCS:
        return HASSETTE_WIRE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HASSETTE_WIRE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HASSETTE_WIRE_TOKEN.sub(_hassette_wire_replace, text)
