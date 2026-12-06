"""مولّد تلقائياً — مكتبة launchdarkly_server_sdk_ai لـ APL.

مكتبة ldai للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ldai، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LAUNCHDARKLY_SERVER_SDK_AI_FUNCS = {
    "لدي_اجينت_جراف_اجينت_جراف_ديفينيتيون": "ldai.agent_graph.AgentGraphDefinition",
    "لدي_اجينت_جراف_اجينت_جراف_ديفينيتيون_اعكس_ترافيرس": "ldai.agent_graph.AgentGraphDefinition.reverse_traverse",
    "لدي_اجينت_جراف_اجينت_جراف_ديفينيتيون_بويلد_نوديس": "ldai.agent_graph.AgentGraphDefinition.build_nodes",
    "لدي_اجينت_جراف_اجينت_جراف_ديفينيتيون_ترافيرس": "ldai.agent_graph.AgentGraphDefinition.traverse",
    "لدي_اجينت_جراف_اجينت_جراف_ديفينيتيون_تيرمينال_نوديس": "ldai.agent_graph.AgentGraphDefinition.terminal_nodes",
    "لدي_اجينت_جراف_اجينت_جراف_ديفينيتيون_جلب_بارينت_نوديس": "ldai.agent_graph.AgentGraphDefinition.get_parent_nodes",
    "لدي_اجينت_جراف_اجينت_جراف_ديفينيتيون_جلب_تشيلد_نوديس": "ldai.agent_graph.AgentGraphDefinition.get_child_nodes",
    "لدي_اجينت_جراف_اجينت_جراف_ديفينيتيون_جلب_نود": "ldai.agent_graph.AgentGraphDefinition.get_node",
    "لدي_اجينت_جراف_اجينت_جراف_ديفينيتيون_روت": "ldai.agent_graph.AgentGraphDefinition.root",
    "لدي_اجينت_جراف_اجينت_جراف_ديفينيتيون_هل_ينابليد": "ldai.agent_graph.AgentGraphDefinition.is_enabled",
    "لدي_اجينت_جراف_اجينت_جراف_نود": "ldai.agent_graph.AgentGraphNode",
    "لدي_اجينت_جراف_اجينت_جراف_نود_جلب_إعداد": "ldai.agent_graph.AgentGraphNode.get_config",
    "لدي_اجينت_جراف_اجينت_جراف_نود_جلب_مفتاح": "ldai.agent_graph.AgentGraphNode.get_key",
    "لدي_اجينت_جراف_اجينت_جراف_نود_جلب_يدجيس": "ldai.agent_graph.AgentGraphNode.get_edges",
    "لدي_اجينت_جراف_اجينت_جراف_نود_هل_تيرمينال": "ldai.agent_graph.AgentGraphNode.is_terminal",
    "لدي_بروفيديرس_أنواع_AI_جراف_متري_سوماري": "ldai.providers.types.AIGraphMetricSummary",
    "لدي_بروفيديرس_أنواع_AI_جراف_ميتريكس": "ldai.providers.types.AIGraphMetrics",
    "لدي_بروفيديرس_أنواع_LDAI_ميتريكس": "ldai.providers.types.LDAIMetrics",
    "لدي_بروفيديرس_أنواع_LDAI_ميتريكس_إلى_قاموس": "ldai.providers.types.LDAIMetrics.to_dict",
    "لدي_بروفيديرس_أنواع_اجينت_جراف_رونير_نتيجة": "ldai.providers.types.AgentGraphRunnerResult",
    "لدي_بروفيديرس_أنواع_جودج_نتيجة": "ldai.providers.types.JudgeResult",
    "لدي_بروفيديرس_أنواع_جودج_نتيجة_إلى_قاموس": "ldai.providers.types.JudgeResult.to_dict",
    "لدي_بروفيديرس_أنواع_رونير_نتيجة": "ldai.providers.types.RunnerResult",
    "لدي_بروفيديرس_أنواع_ماناجيد_جراف_نتيجة": "ldai.providers.types.ManagedGraphResult",
    "لدي_بروفيديرس_أنواع_ماناجيد_نتيجة": "ldai.providers.types.ManagedResult",
    "لدي_بروفيديرس_اجينت_جراف_رونير_اجينت_جراف_رونير": "ldai.providers.agent_graph_runner.AgentGraphRunner",
    "لدي_بروفيديرس_اجينت_جراف_رونير_اجينت_جراف_رونير_شغّل": "ldai.providers.agent_graph_runner.AgentGraphRunner.run",
    "لدي_بروفيديرس_رونير_رونير": "ldai.providers.runner.Runner",
    "لدي_بروفيديرس_رونير_رونير_شغّل": "ldai.providers.runner.Runner.run",
    "لدي_بروفيديرس_رونير_فاكتوري_رونير_فاكتوري": "ldai.providers.runner_factory.RunnerFactory",
    "لدي_بروفيديرس_رونير_فاكتوري_رونير_فاكتوري_إنشاء_اجينت": "ldai.providers.runner_factory.RunnerFactory.create_agent",
    "لدي_بروفيديرس_رونير_فاكتوري_رونير_فاكتوري_إنشاء_اجينت_جراف": "ldai.providers.runner_factory.RunnerFactory.create_agent_graph",
    "لدي_بروفيديرس_رونير_فاكتوري_رونير_فاكتوري_إنشاء_موديل": "ldai.providers.runner_factory.RunnerFactory.create_model",
    "لدي_بروفيديرس_ي_بروفيدير_AI_بروفيدير": "ldai.providers.ai_provider.AIProvider",
    "لدي_بروفيديرس_ي_بروفيدير_AI_بروفيدير_إنشاء_اجينت": "ldai.providers.ai_provider.AIProvider.create_agent",
    "لدي_بروفيديرس_ي_بروفيدير_AI_بروفيدير_إنشاء_اجينت_جراف": "ldai.providers.ai_provider.AIProvider.create_agent_graph",
    "لدي_بروفيديرس_ي_بروفيدير_AI_بروفيدير_إنشاء_موديل": "ldai.providers.ai_provider.AIProvider.create_model",
    "لدي_تراكير_AI_جراف_تراكير": "ldai.tracker.AIGraphTracker",
    "لدي_تراكير_AI_جراف_تراكير_تراك_إجمالي_توكينس": "ldai.tracker.AIGraphTracker.track_total_tokens",
    "لدي_تراكير_AI_جراف_تراكير_تراك_جراف_ميتريكس_من": "ldai.tracker.AIGraphTracker.track_graph_metrics_of",
    "لدي_تراكير_AI_جراف_تراكير_تراك_جراف_ميتريكس_من_اسينك": "ldai.tracker.AIGraphTracker.track_graph_metrics_of_async",
    "لدي_تراكير_AI_جراف_تراكير_تراك_دوراتيون": "ldai.tracker.AIGraphTracker.track_duration",
    "لدي_تراكير_AI_جراف_تراكير_تراك_ريديريكت": "ldai.tracker.AIGraphTracker.track_redirect",
    "لدي_تراكير_AI_جراف_تراكير_تراك_مسار": "ldai.tracker.AIGraphTracker.track_path",
    "لدي_تراكير_AI_جراف_تراكير_تراك_هاندوف_سوكسيس": "ldai.tracker.AIGraphTracker.track_handoff_success",
    "لدي_تراكير_AI_جراف_تراكير_تراك_هاندوف_فيلور": "ldai.tracker.AIGraphTracker.track_handoff_failure",
    "لدي_تراكير_AI_جراف_تراكير_تراك_ينفوكاتيون_سوكسيس": "ldai.tracker.AIGraphTracker.track_invocation_success",
    "لدي_تراكير_AI_جراف_تراكير_تراك_ينفوكاتيون_فيلور": "ldai.tracker.AIGraphTracker.track_invocation_failure",
    "لدي_تراكير_AI_جراف_تراكير_جلب_سوماري": "ldai.tracker.AIGraphTracker.get_summary",
    "لدي_تراكير_LDAI_إعداد_تراكير": "ldai.tracker.LDAIConfigTracker",
    "لدي_تراكير_LDAI_إعداد_تراكير_تراك_توكينس": "ldai.tracker.LDAIConfigTracker.track_tokens",
    "لدي_تراكير_LDAI_إعداد_تراكير_تراك_تول_استدعاء": "ldai.tracker.LDAIConfigTracker.track_tool_call",
    "لدي_تراكير_LDAI_إعداد_تراكير_تراك_تول_كالس": "ldai.tracker.LDAIConfigTracker.track_tool_calls",
    "لدي_تراكير_LDAI_إعداد_تراكير_تراك_جودج_نتيجة": "ldai.tracker.LDAIConfigTracker.track_judge_result",
    "لدي_تراكير_LDAI_إعداد_تراكير_تراك_خطأ": "ldai.tracker.LDAIConfigTracker.track_error",
    "لدي_تراكير_LDAI_إعداد_تراكير_تراك_دوراتيون": "ldai.tracker.LDAIConfigTracker.track_duration",
    "لدي_تراكير_LDAI_إعداد_تراكير_تراك_دوراتيون_من": "ldai.tracker.LDAIConfigTracker.track_duration_of",
    "لدي_تراكير_LDAI_إعداد_تراكير_تراك_سوكسيس": "ldai.tracker.LDAIConfigTracker.track_success",
    "لدي_تراكير_LDAI_إعداد_تراكير_تراك_فيدباك": "ldai.tracker.LDAIConfigTracker.track_feedback",
    "لدي_تراكير_LDAI_إعداد_تراكير_تراك_ميتريكس_من": "ldai.tracker.LDAIConfigTracker.track_metrics_of",
    "لدي_تراكير_LDAI_إعداد_تراكير_تراك_ميتريكس_من_اسينك": "ldai.tracker.LDAIConfigTracker.track_metrics_of_async",
    "لدي_تراكير_LDAI_إعداد_تراكير_تراك_وقت_إلى_أول_توكين": "ldai.tracker.LDAIConfigTracker.track_time_to_first_token",
    "لدي_تراكير_LDAI_إعداد_تراكير_جلب_سوماري": "ldai.tracker.LDAIConfigTracker.get_summary",
    "لدي_تراكير_LDAI_إعداد_تراكير_فروم_ريسومبتيون_توكين": "ldai.tracker.LDAIConfigTracker.from_resumption_token",
    "لدي_تراكير_LDAI_متري_سوماري": "ldai.tracker.LDAIMetricSummary",
    "لدي_تراكير_توكين_وساج": "ldai.tracker.TokenUsage",
    "لدي_تراكير_فيدباك_كيند": "ldai.tracker.FeedbackKind",
    "لدي_جودج_جودج": "ldai.judge.Judge",
    "لدي_جودج_جودج_جلب_موديل_رونير": "ldai.judge.Judge.get_model_runner",
    "لدي_جودج_جودج_جلب_ي_إعداد": "ldai.judge.Judge.get_ai_config",
    "لدي_جودج_جودج_يفالوات": "ldai.judge.Judge.evaluate",
    "لدي_جودج_جودج_يفالوات_ميساجيس": "ldai.judge.Judge.evaluate_messages",
    "لدي_جودج_يفالواتيون_ستشيما_بويلدير_يفالواتيون_ستشيما_بويلدير": "ldai.judge.evaluation_schema_builder.EvaluationSchemaBuilder",
    "لدي_جودج_يفالواتيون_ستشيما_بويلدير_يفالواتيون_ستشيما_بويلدير_بويلد": "ldai.judge.evaluation_schema_builder.EvaluationSchemaBuilder.build",
    "لدي_كلينت_LDAI_كلينت": "ldai.client.LDAIClient",
    "لدي_كلينت_LDAI_كلينت_إنشاء_اجينت": "ldai.client.LDAIClient.create_agent",
    "لدي_كلينت_LDAI_كلينت_إنشاء_اجينت_جراف": "ldai.client.LDAIClient.create_agent_graph",
    "لدي_كلينت_LDAI_كلينت_إنشاء_تراكير": "ldai.client.LDAIClient.create_tracker",
    "لدي_كلينت_LDAI_كلينت_إنشاء_جودج": "ldai.client.LDAIClient.create_judge",
    "لدي_كلينت_LDAI_كلينت_إنشاء_موديل": "ldai.client.LDAIClient.create_model",
    "لدي_كلينت_LDAI_كلينت_اجينت_إعداد": "ldai.client.LDAIClient.agent_config",
    "لدي_كلينت_LDAI_كلينت_اجينت_إعداد_تيمبلات": "ldai.client.LDAIClient.agent_config_template",
    "لدي_كلينت_LDAI_كلينت_اجينت_جراف": "ldai.client.LDAIClient.agent_graph",
    "لدي_كلينت_LDAI_كلينت_اجينت_كونفيجس": "ldai.client.LDAIClient.agent_configs",
    "لدي_كلينت_LDAI_كلينت_جودج_إعداد": "ldai.client.LDAIClient.judge_config",
    "لدي_كلينت_LDAI_كلينت_جودج_إعداد_تيمبلات": "ldai.client.LDAIClient.judge_config_template",
    "لدي_كلينت_LDAI_كلينت_كومبليتيون_إعداد": "ldai.client.LDAIClient.completion_config",
    "لدي_كلينت_LDAI_كلينت_كومبليتيون_إعداد_تيمبلات": "ldai.client.LDAIClient.completion_config_template",
    "لدي_ماناجيد_اجينت_جراف_ماناجيد_اجينت_جراف": "ldai.managed_agent_graph.ManagedAgentGraph",
    "لدي_ماناجيد_اجينت_جراف_ماناجيد_اجينت_جراف_جلب_اجينت_جراف_رونير": "ldai.managed_agent_graph.ManagedAgentGraph.get_agent_graph_runner",
    "لدي_ماناجيد_اجينت_جراف_ماناجيد_اجينت_جراف_شغّل": "ldai.managed_agent_graph.ManagedAgentGraph.run",
    "لدي_ماناجيد_اجينت_ماناجيد_اجينت": "ldai.managed_agent.ManagedAgent",
    "لدي_ماناجيد_اجينت_ماناجيد_اجينت_جلب_إعداد": "ldai.managed_agent.ManagedAgent.get_config",
    "لدي_ماناجيد_اجينت_ماناجيد_اجينت_جلب_اجينت_رونير": "ldai.managed_agent.ManagedAgent.get_agent_runner",
    "لدي_ماناجيد_اجينت_ماناجيد_اجينت_شغّل": "ldai.managed_agent.ManagedAgent.run",
    "لدي_ماناجيد_موديل_ماناجيد_موديل": "ldai.managed_model.ManagedModel",
    "لدي_ماناجيد_موديل_ماناجيد_موديل_جلب_إعداد": "ldai.managed_model.ManagedModel.get_config",
    "لدي_ماناجيد_موديل_ماناجيد_موديل_جلب_موديل_رونير": "ldai.managed_model.ManagedModel.get_model_runner",
    "لدي_ماناجيد_موديل_ماناجيد_موديل_شغّل": "ldai.managed_model.ManagedModel.run",
    "لدي_موديلس_AI_إعداد": "ldai.models.AIConfig",
    "لدي_موديلس_AI_إعداد_افتراضي": "ldai.models.AIConfigDefault",
    "لدي_موديلس_AI_إعداد_افتراضي_ديسابليد": "ldai.models.AIConfigDefault.disabled",
    "لدي_موديلس_AI_اجينت_إعداد": "ldai.models.AIAgentConfig",
    "لدي_موديلس_AI_اجينت_إعداد_إلى_قاموس": "ldai.models.AIAgentConfig.to_dict",
    "لدي_موديلس_AI_اجينت_إعداد_افتراضي": "ldai.models.AIAgentConfigDefault",
    "لدي_موديلس_AI_اجينت_إعداد_افتراضي_إلى_قاموس": "ldai.models.AIAgentConfigDefault.to_dict",
    "لدي_موديلس_AI_اجينت_إعداد_ريكويست": "ldai.models.AIAgentConfigRequest",
    "لدي_موديلس_AI_اجينت_جراف_إعداد": "ldai.models.AIAgentGraphConfig",
    "لدي_موديلس_AI_جودج_إعداد": "ldai.models.AIJudgeConfig",
    "لدي_موديلس_AI_جودج_إعداد_إلى_قاموس": "ldai.models.AIJudgeConfig.to_dict",
    "لدي_موديلس_AI_جودج_إعداد_افتراضي": "ldai.models.AIJudgeConfigDefault",
    "لدي_موديلس_AI_جودج_إعداد_افتراضي_إلى_قاموس": "ldai.models.AIJudgeConfigDefault.to_dict",
    "لدي_موديلس_AI_كومبليتيون_إعداد": "ldai.models.AICompletionConfig",
    "لدي_موديلس_AI_كومبليتيون_إعداد_إلى_قاموس": "ldai.models.AICompletionConfig.to_dict",
    "لدي_موديلس_AI_كومبليتيون_إعداد_افتراضي": "ldai.models.AICompletionConfigDefault",
    "لدي_موديلس_AI_كومبليتيون_إعداد_افتراضي_إلى_قاموس": "ldai.models.AICompletionConfigDefault.to_dict",
    "لدي_موديلس_LD_تول": "ldai.models.LDTool",
    "لدي_موديلس_LD_تول_إلى_قاموس": "ldai.models.LDTool.to_dict",
    "لدي_موديلس_LD_ميساج": "ldai.models.LDMessage",
    "لدي_موديلس_LD_ميساج_إلى_قاموس": "ldai.models.LDMessage.to_dict",
    "لدي_موديلس_بروفيدير_إعداد": "ldai.models.ProviderConfig",
    "لدي_موديلس_بروفيدير_إعداد_إلى_قاموس": "ldai.models.ProviderConfig.to_dict",
    "لدي_موديلس_جودج_كونفيجوراتيون": "ldai.models.JudgeConfiguration",
    "لدي_موديلس_جودج_كونفيجوراتيون_إلى_قاموس": "ldai.models.JudgeConfiguration.to_dict",
    "لدي_موديلس_موديل_إعداد": "ldai.models.ModelConfig",
    "لدي_موديلس_موديل_إعداد_إلى_قاموس": "ldai.models.ModelConfig.to_dict",
    "لدي_موديلس_موديل_إعداد_جلب_باراميتير": "ldai.models.ModelConfig.get_parameter",
    "لدي_موديلس_موديل_إعداد_جلب_كوستوم": "ldai.models.ModelConfig.get_custom",
    "لدي_موديلس_يدج": "ldai.models.Edge",
    "لدي_يفالواتور_يفالواتور": "ldai.evaluator.Evaluator",
    "لدي_يفالواتور_يفالواتور_نوب": "ldai.evaluator.Evaluator.noop",
    "لدي_يفالواتور_يفالواتور_يفالوات": "ldai.evaluator.Evaluator.evaluate",
}

LAUNCHDARKLY_SERVER_SDK_AI_CONSTS = {
    "لدي_تراكير_TYPE_تشيكينج": "ldai.tracker.TYPE_CHECKING",
    "لدي_سدك_معلومات_AI_SDK_NAME": "ldai.sdk_info.AI_SDK_NAME",
    "لدي_سدك_معلومات_AI_SDK_فيرسيون": "ldai.sdk_info.AI_SDK_VERSION",
    "لدي_سدك_معلومات_AI_SDK_لانجواج": "ldai.sdk_info.AI_SDK_LANGUAGE",
    "لدي_كلينت_AI_SDK_NAME": "ldai.client.AI_SDK_NAME",
    "لدي_كلينت_AI_SDK_فيرسيون": "ldai.client.AI_SDK_VERSION",
    "لدي_كلينت_AI_SDK_لانجواج": "ldai.client.AI_SDK_LANGUAGE",
    "لدي_موديلس_TYPE_تشيكينج": "ldai.models.TYPE_CHECKING",
}

IMPORT_MODULES = ['ldai', 'ldai.agent_graph', 'ldai.client', 'ldai.evaluator', 'ldai.judge', 'ldai.judge.evaluation_schema_builder', 'ldai.managed_agent', 'ldai.managed_agent_graph', 'ldai.managed_model', 'ldai.models', 'ldai.providers.agent_graph_runner', 'ldai.providers.ai_provider', 'ldai.providers.runner', 'ldai.providers.runner_factory', 'ldai.providers.types', 'ldai.sdk_info', 'ldai.tracker']
IMPORT_CHECK = r"(?<![\w.])(?:ldai)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LAUNCHDARKLY_SERVER_SDK_AI_HELP = [
    "# launchdarkly_server_sdk_ai - مكتبة ldai للغة APL",
]

_LAUNCHDARKLY_SERVER_SDK_AI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _launchdarkly_server_sdk_ai_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LAUNCHDARKLY_SERVER_SDK_AI_CONSTS:
        return LAUNCHDARKLY_SERVER_SDK_AI_CONSTS[word]
    if word in LAUNCHDARKLY_SERVER_SDK_AI_FUNCS:
        return LAUNCHDARKLY_SERVER_SDK_AI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LAUNCHDARKLY_SERVER_SDK_AI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LAUNCHDARKLY_SERVER_SDK_AI_TOKEN.sub(_launchdarkly_server_sdk_ai_replace, text)
