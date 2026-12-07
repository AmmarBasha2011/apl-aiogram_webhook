"""مولّد تلقائياً — مكتبة aiogram_webhook لـ APL.

مكتبة aiogram_webhook للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aiogram_webhook، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIOGRAM_WEBHOOK_FUNCS = {
    "يوجرام_ويبهوك_تاسكس_تاسك_تراكير": "aiogram_webhook.tasks.TaskTracker",
    "يوجرام_ويبهوك_تاسكس_تاسك_تراكير_أغلق": "aiogram_webhook.tasks.TaskTracker.close",
    "يوجرام_ويبهوك_تاسكس_تاسك_تراكير_سباون": "aiogram_webhook.tasks.TaskTracker.spawn",
    "يوجرام_ويبهوك_جات_ريكويست_جات": "aiogram_webhook.gate.RequestGate",
    "يوجرام_ويبهوك_جات_ريكويست_جات_أغلق": "aiogram_webhook.gate.RequestGate.close",
    "يوجرام_ويبهوك_جات_ريكويست_جات_افتح": "aiogram_webhook.gate.RequestGate.open",
    "يوجرام_ويبهوك_جات_ريكويست_جات_ينتير": "aiogram_webhook.gate.RequestGate.enter",
    "يوجرام_ويبهوك_جات_ريكويست_جات_ينسور_افتح": "aiogram_webhook.gate.RequestGate.ensure_open",
    "يوجرام_ويبهوك_راوت_إعداد_فاليدات_راوت_إعداد": "aiogram_webhook.route.config.validate_route_config",
    "يوجرام_ويبهوك_راوت_بارامس_بوت_توكين_بارام": "aiogram_webhook.route.params.BotTokenParam",
    "يوجرام_ويبهوك_راوت_بارامس_بوت_توكين_بارام_بارس": "aiogram_webhook.route.params.BotTokenParam.parse",
    "يوجرام_ويبهوك_راوت_بارامس_بوت_توكين_بارام_بويلد": "aiogram_webhook.route.params.BotTokenParam.build",
    "يوجرام_ويبهوك_راوت_بارامس_بوت_يد_بارام": "aiogram_webhook.route.params.BotIdParam",
    "يوجرام_ويبهوك_راوت_بارامس_بوت_يد_بارام_بارس": "aiogram_webhook.route.params.BotIdParam.parse",
    "يوجرام_ويبهوك_راوت_بارامس_بوت_يد_بارام_بويلد": "aiogram_webhook.route.params.BotIdParam.build",
    "يوجرام_ويبهوك_راوت_بارامس_راوت_بارام": "aiogram_webhook.route.params.RouteParam",
    "يوجرام_ويبهوك_راوت_بارامس_راوت_بارام_بارس": "aiogram_webhook.route.params.RouteParam.parse",
    "يوجرام_ويبهوك_راوت_بارامس_راوت_بارام_بويلد": "aiogram_webhook.route.params.RouteParam.build",
    "يوجرام_ويبهوك_راوت_بارامس_راوت_بارام_بيندينج": "aiogram_webhook.route.params.RouteParamBinding",
    "يوجرام_ويبهوك_راوت_راوت_راوت": "aiogram_webhook.route.route.Route",
    "يوجرام_ويبهوك_راوت_راوت_راوت_بويلد_ورل": "aiogram_webhook.route.route.Route.build_url",
    "يوجرام_ويبهوك_راوت_راوت_راوت_طابق": "aiogram_webhook.route.route.Route.match",
    "يوجرام_ويبهوك_راوت_كويري_ريف": "aiogram_webhook.route.query.Ref",
    "يوجرام_ويبهوك_راوت_كويري_ريف_ريكويريد_بارامس": "aiogram_webhook.route.query.Ref.required_params",
    "يوجرام_ويبهوك_راوت_كويري_ريف_ريندير": "aiogram_webhook.route.query.Ref.render",
    "يوجرام_ويبهوك_راوت_كويري_كونست": "aiogram_webhook.route.query.Const",
    "يوجرام_ويبهوك_راوت_كويري_كونست_ريكويريد_بارامس": "aiogram_webhook.route.query.Const.required_params",
    "يوجرام_ويبهوك_راوت_كويري_كونست_ريندير": "aiogram_webhook.route.query.Const.render",
    "يوجرام_ويبهوك_راوت_كويري_كويري_سبيك": "aiogram_webhook.route.query.QuerySpec",
    "يوجرام_ويبهوك_راوت_كويري_كويري_سبيك_بويلد_عناصر": "aiogram_webhook.route.query.QuerySpec.build_items",
    "يوجرام_ويبهوك_راوت_كويري_كويري_سبيك_ريكويريد_بارامس": "aiogram_webhook.route.query.QuerySpec.required_params",
    "يوجرام_ويبهوك_راوت_كويري_كويري_سبيك_طابق": "aiogram_webhook.route.query.QuerySpec.match",
    "يوجرام_ويبهوك_راوت_كويري_كويري_سبيك_فروم_مابينج": "aiogram_webhook.route.query.QuerySpec.from_mapping",
    "يوجرام_ويبهوك_راوت_كويري_كويري_قيم_طابق": "aiogram_webhook.route.query.query_values_match",
    "يوجرام_ويبهوك_راوت_كويري_كويري_قيمة": "aiogram_webhook.route.query.QueryValue",
    "يوجرام_ويبهوك_راوت_كويري_كويري_قيمة_ريكويريد_بارامس": "aiogram_webhook.route.query.QueryValue.required_params",
    "يوجرام_ويبهوك_راوت_كويري_كويري_قيمة_ريندير": "aiogram_webhook.route.query.QueryValue.render",
    "يوجرام_ويبهوك_راوت_كويري_نورماليز_كويري": "aiogram_webhook.route.query.normalize_query",
    "يوجرام_ويبهوك_راوت_مسار_مسار_تيمبلات": "aiogram_webhook.route.path.PathTemplate",
    "يوجرام_ويبهوك_راوت_مسار_مسار_تيمبلات_بويلد": "aiogram_webhook.route.path.PathTemplate.build",
    "يوجرام_ويبهوك_راوت_مسار_مسار_تيمبلات_فروم_ينبوت": "aiogram_webhook.route.path.PathTemplate.from_input",
    "يوجرام_ويبهوك_راوت_مسار_نورماليز_مسار": "aiogram_webhook.route.path.normalize_path",
    "يوجرام_ويبهوك_راوت_مسار_يكستراكت_مسار_بارام_ناميس": "aiogram_webhook.route.path.extract_path_param_names",
    "يوجرام_ويبهوك_راوت_ورل_بريبار_أساس_ورل": "aiogram_webhook.route.url.prepare_base_url",
    "يوجرام_ويبهوك_راوت_يرورس_راوت_إعداد_خطأ": "aiogram_webhook.route.errors.RouteConfigError",
    "يوجرام_ويبهوك_راوت_يرورس_راوت_بويلد_خطأ": "aiogram_webhook.route.errors.RouteBuildError",
    "يوجرام_ويبهوك_راوت_يرورس_راوت_بويلد_ميسينج_بارام_خطأ": "aiogram_webhook.route.errors.RouteBuildMissingParamError",
    "يوجرام_ويبهوك_راوت_يرورس_راوت_بويلد_ينفاليد_مسار_تيمبلات_خطأ": "aiogram_webhook.route.errors.RouteBuildInvalidPathTemplateError",
    "يوجرام_ويبهوك_راوت_يرورس_راوت_خطأ": "aiogram_webhook.route.errors.RouteError",
    "يوجرام_ويبهوك_راوت_يرورس_راوت_طابق_خطأ": "aiogram_webhook.route.errors.RouteMatchError",
    "يوجرام_ويبهوك_راوت_يرورس_ريبيتيد_مسار_بارام_خطأ": "aiogram_webhook.route.errors.RepeatedPathParamError",
    "يوجرام_ويبهوك_راوت_يرورس_فورمات_ناميس": "aiogram_webhook.route.errors.format_names",
    "يوجرام_ويبهوك_راوت_يرورس_كويري_بارام_ميسماتش_خطأ": "aiogram_webhook.route.errors.QueryParamMismatchError",
    "يوجرام_ويبهوك_راوت_يرورس_ميسينج_راوت_بارام_ديكلاراتيون_خطأ": "aiogram_webhook.route.errors.MissingRouteParamDeclarationError",
    "يوجرام_ويبهوك_راوت_يرورس_ميسينج_كويري_بارام_خطأ": "aiogram_webhook.route.errors.MissingQueryParamError",
    "يوجرام_ويبهوك_راوت_يرورس_ميسينج_مسار_بارام_خطأ": "aiogram_webhook.route.errors.MissingPathParamError",
    "يوجرام_ويبهوك_راوت_يرورس_ونكنون_كويري_بارام_ريفيرينك_خطأ": "aiogram_webhook.route.errors.UnknownQueryParamReferenceError",
    "يوجرام_ويبهوك_راوت_يرورس_ونوسيد_راوت_بارام_ديكلاراتيون_خطأ": "aiogram_webhook.route.errors.UnusedRouteParamDeclarationError",
    "يوجرام_ويبهوك_راوت_يرورس_ونيكسبيكتيد_كويري_بارام_خطأ": "aiogram_webhook.route.errors.UnexpectedQueryParamError",
    "يوجرام_ويبهوك_راوت_يرورس_ينفاليد_أساس_ورل_خطأ": "aiogram_webhook.route.errors.InvalidBaseUrlError",
    "يوجرام_ويبهوك_راوت_يرورس_ينفاليد_راوت_مسار_خطأ": "aiogram_webhook.route.errors.InvalidRoutePathError",
    "يوجرام_ويبهوك_راوت_يرورس_ينفاليد_مسار_بارام_خطأ": "aiogram_webhook.route.errors.InvalidPathParamError",
    "يوجرام_ويبهوك_راوت_يرورس_ينفاليد_مسار_تيمبلات_خطأ": "aiogram_webhook.route.errors.InvalidPathTemplateError",
    "يوجرام_ويبهوك_سيكوريتي_تشيكس_تشيك_سيكوريتي_تشيك": "aiogram_webhook.security.checks.check.SecurityCheck",
    "يوجرام_ويبهوك_سيكوريتي_تشيكس_تشيك_سيكوريتي_تشيك_فيريفي": "aiogram_webhook.security.checks.check.SecurityCheck.verify",
    "يوجرام_ويبهوك_سيكوريتي_تشيكس_يب_IP_تشيك": "aiogram_webhook.security.checks.ip.IPCheck",
    "يوجرام_ويبهوك_سيكوريتي_تشيكس_يب_IP_تشيك_فيريفي": "aiogram_webhook.security.checks.ip.IPCheck.verify",
    "يوجرام_ويبهوك_سيكوريتي_سيكريت_توكين_ستاتيك_سيكريت_توكين": "aiogram_webhook.security.secret_token.StaticSecretToken",
    "يوجرام_ويبهوك_سيكوريتي_سيكريت_توكين_ستاتيك_سيكريت_توكين_سيكريت_توكين": "aiogram_webhook.security.secret_token.StaticSecretToken.secret_token",
    "يوجرام_ويبهوك_سيكوريتي_سيكريت_توكين_سيكريت_توكين": "aiogram_webhook.security.secret_token.SecretToken",
    "يوجرام_ويبهوك_سيكوريتي_سيكريت_توكين_سيكريت_توكين_سيكريت_توكين": "aiogram_webhook.security.secret_token.SecretToken.secret_token",
    "يوجرام_ويبهوك_سيكوريتي_سيكريت_توكين_سيكريت_توكين_فيريفي": "aiogram_webhook.security.secret_token.SecretToken.verify",
    "يوجرام_ويبهوك_سيكوريتي_سيكوريتي_سيكوريتي": "aiogram_webhook.security.security.Security",
    "يوجرام_ويبهوك_سيكوريتي_سيكوريتي_سيكوريتي_سيكريت_توكين": "aiogram_webhook.security.security.Security.secret_token",
    "يوجرام_ويبهوك_سيكوريتي_سيكوريتي_سيكوريتي_فيريفي": "aiogram_webhook.security.security.Security.verify",
    "يوجرام_ويبهوك_سيكوريتي_يرورس_سيكريت_توكين_خطأ": "aiogram_webhook.security.errors.SecretTokenError",
    "يوجرام_ويبهوك_سيكوريتي_يرورس_سيكوريتي_تشيك_خطأ": "aiogram_webhook.security.errors.SecurityCheckError",
    "يوجرام_ويبهوك_سيكوريتي_يرورس_سيكوريتي_خطأ": "aiogram_webhook.security.errors.SecurityError",
    "يوجرام_ويبهوك_كونفيجس_بوت_بوت_إعداد": "aiogram_webhook.configs.bot.BotConfig",
    "يوجرام_ويبهوك_كونفيجس_ويبهوك_ويبهوك_إعداد": "aiogram_webhook.configs.webhook.WebhookConfig",
    "يوجرام_ويبهوك_لوجس_جلب_لوجير": "aiogram_webhook.logs.get_logger",
    "يوجرام_ويبهوك_لوجس_سجل_ويبهوك_خطأ": "aiogram_webhook.logs.log_webhook_error",
    "يوجرام_ويبهوك_وتيلس_إعداد_داتاكلاس_إعداد_إلى_كوارجس": "aiogram_webhook.utils.config.dataclass_config_to_kwargs",
    "يوجرام_ويبهوك_وتيلس_إعداد_وميتيد_نوع": "aiogram_webhook.utils.config.OmittedType",
    "يوجرام_ويبهوك_ويب_أساس_ويب_ادابتير": "aiogram_webhook.web.base.WebAdapter",
    "يوجرام_ويبهوك_ويب_أساس_ويب_ادابتير_بيلود_ريسبونس": "aiogram_webhook.web.base.WebAdapter.payload_response",
    "يوجرام_ويبهوك_ويب_أساس_ويب_ادابتير_بيند_ريكويست": "aiogram_webhook.web.base.WebAdapter.bind_request",
    "يوجرام_ويبهوك_ويب_أساس_ويب_ادابتير_جسون_ريسبونس": "aiogram_webhook.web.base.WebAdapter.json_response",
    "يوجرام_ويبهوك_ويب_أساس_ويب_ادابتير_ريجيستير": "aiogram_webhook.web.base.WebAdapter.register",
    "يوجرام_ويبهوك_ويب_أساس_ويب_ريكويست": "aiogram_webhook.web.base.WebRequest",
    "يوجرام_ويبهوك_ويب_أساس_ويب_ريكويست_جسون": "aiogram_webhook.web.base.WebRequest.json",
    "يوجرام_ويبهوك_ويب_فاستابي_فاست_API_ادابتير": "aiogram_webhook.web.fastapi.FastAPIAdapter",
    "يوجرام_ويبهوك_ويب_فاستابي_فاست_API_ادابتير_بيلود_ريسبونس": "aiogram_webhook.web.fastapi.FastAPIAdapter.payload_response",
    "يوجرام_ويبهوك_ويب_فاستابي_فاست_API_ادابتير_بيند_ريكويست": "aiogram_webhook.web.fastapi.FastAPIAdapter.bind_request",
    "يوجرام_ويبهوك_ويب_فاستابي_فاست_API_ادابتير_جسون_ريسبونس": "aiogram_webhook.web.fastapi.FastAPIAdapter.json_response",
    "يوجرام_ويبهوك_ويب_فاستابي_فاست_API_ادابتير_ريجيستير": "aiogram_webhook.web.fastapi.FastAPIAdapter.register",
    "يوجرام_ويبهوك_ويب_فاستابي_فاست_API_ويب_ريكويست": "aiogram_webhook.web.fastapi.FastAPIWebRequest",
    "يوجرام_ويبهوك_ويب_فاستابي_فاست_API_ويب_ريكويست_جسون": "aiogram_webhook.web.fastapi.FastAPIWebRequest.json",
    "يوجرام_ويبهوك_ويب_يوهتب_يوهتب_ادابتير": "aiogram_webhook.web.aiohttp.AiohttpAdapter",
    "يوجرام_ويبهوك_ويب_يوهتب_يوهتب_ادابتير_بيلود_ريسبونس": "aiogram_webhook.web.aiohttp.AiohttpAdapter.payload_response",
    "يوجرام_ويبهوك_ويب_يوهتب_يوهتب_ادابتير_بيند_ريكويست": "aiogram_webhook.web.aiohttp.AiohttpAdapter.bind_request",
    "يوجرام_ويبهوك_ويب_يوهتب_يوهتب_ادابتير_جسون_ريسبونس": "aiogram_webhook.web.aiohttp.AiohttpAdapter.json_response",
    "يوجرام_ويبهوك_ويب_يوهتب_يوهتب_ادابتير_ريجيستير": "aiogram_webhook.web.aiohttp.AiohttpAdapter.register",
    "يوجرام_ويبهوك_ويب_يوهتب_يوهتب_ويب_ريكويست": "aiogram_webhook.web.aiohttp.AiohttpWebRequest",
    "يوجرام_ويبهوك_ويب_يوهتب_يوهتب_ويب_ريكويست_جسون": "aiogram_webhook.web.aiohttp.AiohttpWebRequest.json",
    "يوجرام_ويبهوك_يرورس_يوجرام_ويبهوك_خطأ": "aiogram_webhook.errors.AiogramWebhookError",
    "يوجرام_ويبهوك_يرورس_يوجرام_ويبهوك_خطأ_ريسبونس_بيلود": "aiogram_webhook.errors.AiogramWebhookError.response_payload",
    "يوجرام_ويبهوك_ينجينيس_أساس_أساس_ويبهوك_ينجين": "aiogram_webhook.engines.base.BaseWebhookEngine",
    "يوجرام_ويبهوك_ينجينيس_أساس_أساس_ويبهوك_ينجين_ريجيستير": "aiogram_webhook.engines.base.BaseWebhookEngine.register",
    "يوجرام_ويبهوك_ينجينيس_أساس_أساس_ويبهوك_ينجين_عند_ستارتوب": "aiogram_webhook.engines.base.BaseWebhookEngine.on_startup",
    "يوجرام_ويبهوك_ينجينيس_أساس_أساس_ويبهوك_ينجين_عند_شوتدون": "aiogram_webhook.engines.base.BaseWebhookEngine.on_shutdown",
    "يوجرام_ويبهوك_ينجينيس_أساس_أساس_ويبهوك_ينجين_هاندل_ريكويست": "aiogram_webhook.engines.base.BaseWebhookEngine.handle_request",
    "يوجرام_ويبهوك_ينجينيس_تارجيت_تارجيت": "aiogram_webhook.engines.target.Target",
    "يوجرام_ويبهوك_ينجينيس_توكين_توكين_ينجين": "aiogram_webhook.engines.token.TokenEngine",
    "يوجرام_ويبهوك_ينجينيس_توكين_توكين_ينجين_أضف_بوت": "aiogram_webhook.engines.token.TokenEngine.add_bot",
    "يوجرام_ويبهوك_ينجينيس_توكين_توكين_ينجين_احذف_بوت": "aiogram_webhook.engines.token.TokenEngine.remove_bot",
    "يوجرام_ويبهوك_ينجينيس_سينجل_سينجل_بوت_ينجين": "aiogram_webhook.engines.single.SingleBotEngine",
    "يوجرام_ويبهوك_ينجينيس_سينجل_سينجل_بوت_ينجين_ضبط_ويبهوك": "aiogram_webhook.engines.single.SingleBotEngine.set_webhook",
    "يوجرام_ويبهوك_ينجينيس_مولتي_أساس_مولتي_بوت_ينجين": "aiogram_webhook.engines.multi.BaseMultiBotEngine",
    "يوجرام_ويبهوك_ينجينيس_يرورس_بوت_نوت_فاوند_خطأ": "aiogram_webhook.engines.errors.BotNotFoundError",
    "يوجرام_ويبهوك_ينجينيس_يرورس_تارجيت_نوت_فاوند_خطأ": "aiogram_webhook.engines.errors.TargetNotFoundError",
    "يوجرام_ويبهوك_ينجينيس_يرورس_ريكويست_هاندلينج_ستوبيد_خطأ": "aiogram_webhook.engines.errors.RequestHandlingStoppedError",
    "يوجرام_ويبهوك_ينجينيس_يرورس_فورمات_ناميس": "aiogram_webhook.engines.errors.format_names",
    "يوجرام_ويبهوك_ينجينيس_يرورس_ينجين_خطأ": "aiogram_webhook.engines.errors.EngineError",
    "يوجرام_ويبهوك_ينجينيس_يرورس_ينفاليد_جسون_خطأ": "aiogram_webhook.engines.errors.InvalidJsonError",
}

AIOGRAM_WEBHOOK_CONSTS = {
    "يوجرام_ويبهوك_سيكوريتي_سيكريت_توكين_سيكريت_TOKEN_هيدير": "aiogram_webhook.security.secret_token.SECRET_TOKEN_HEADER",
    "يوجرام_ويبهوك_لوجس_لوجير_NAME": "aiogram_webhook.logs.LOGGER_NAME",
    "يوجرام_ويبهوك_ينجينيس_توكين_TYPE_تشيكينج": "aiogram_webhook.engines.token.TYPE_CHECKING",
}

IMPORT_MODULES = ['aiogram_webhook', 'aiogram_webhook.configs.bot', 'aiogram_webhook.configs.webhook', 'aiogram_webhook.engines.base', 'aiogram_webhook.engines.errors', 'aiogram_webhook.engines.multi', 'aiogram_webhook.engines.single', 'aiogram_webhook.engines.target', 'aiogram_webhook.engines.token', 'aiogram_webhook.errors', 'aiogram_webhook.gate', 'aiogram_webhook.logs', 'aiogram_webhook.route.config', 'aiogram_webhook.route.errors', 'aiogram_webhook.route.params', 'aiogram_webhook.route.path', 'aiogram_webhook.route.query', 'aiogram_webhook.route.route', 'aiogram_webhook.route.url', 'aiogram_webhook.security.checks.check', 'aiogram_webhook.security.checks.ip', 'aiogram_webhook.security.errors', 'aiogram_webhook.security.secret_token', 'aiogram_webhook.security.security', 'aiogram_webhook.tasks', 'aiogram_webhook.utils.config', 'aiogram_webhook.web.aiohttp', 'aiogram_webhook.web.base', 'aiogram_webhook.web.fastapi']
IMPORT_CHECK = r"(?<![\w.])(?:aiogram_webhook)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIOGRAM_WEBHOOK_HELP = [
    "# aiogram_webhook - مكتبة aiogram_webhook للغة APL",
]

_AIOGRAM_WEBHOOK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aiogram_webhook_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIOGRAM_WEBHOOK_CONSTS:
        return AIOGRAM_WEBHOOK_CONSTS[word]
    if word in AIOGRAM_WEBHOOK_FUNCS:
        return AIOGRAM_WEBHOOK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIOGRAM_WEBHOOK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIOGRAM_WEBHOOK_TOKEN.sub(_aiogram_webhook_replace, text)
