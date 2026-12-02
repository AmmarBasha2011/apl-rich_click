"""مولّد تلقائياً — مكتبة rich_click لـ APL.

واجهات click بتنسيق rich.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rich_click، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RICH_CLICK_FUNCS = {
    "ريتش_كليك_باتش_باتش": "rich_click.patch.patch",
    "ريتش_كليك_باتش_باتش_تيبير": "rich_click.patch.patch_typer",
    "ريتش_كليك_باتش_باتش_ميتا": "rich_click.patch.PatchMeta",
    "ريتش_كليك_باتش_باتش_ميتا_ابك": "rich_click.patch.PatchMetaAbc",
    "ريتش_كليك_باتش_ريتش_جمّع": "rich_click.patch.rich_group",
    "ريتش_كليك_باتش_ريتش_كوماند": "rich_click.patch.rich_command",
    "ريتش_كليك_ديكوراتورس_ارجومينت": "rich_click.decorators.argument",
    "ريتش_كليك_ديكوراتورس_باس_كونتيكست": "rich_click.decorators.pass_context",
    "ريتش_كليك_ديكوراتورس_باسورد_خيار": "rich_click.decorators.password_option",
    "ريتش_كليك_ديكوراتورس_جمّع": "rich_click.decorators.group",
    "ريتش_كليك_ديكوراتورس_خيار": "rich_click.decorators.option",
    "ريتش_كليك_ديكوراتورس_خيار_بانيل": "rich_click.decorators.option_panel",
    "ريتش_كليك_ديكوراتورس_ريتش_إعداد": "rich_click.decorators.rich_config",
    "ريتش_كليك_ديكوراتورس_فيرسيون_خيار": "rich_click.decorators.version_option",
    "ريتش_كليك_ديكوراتورس_كوماند": "rich_click.decorators.command",
    "ريتش_كليك_ديكوراتورس_كوماند_بانيل": "rich_click.decorators.command_panel",
    "ريتش_كليك_ديكوراتورس_كونفيرماتيون_خيار": "rich_click.decorators.confirmation_option",
    "ريتش_كليك_ديكوراتورس_هيلب_خيار": "rich_click.decorators.help_option",
    "ريتش_كليك_ريتش_باراميتير_ريتش_ارجومينت": "rich_click.rich_parameter.RichArgument",
    "ريتش_كليك_ريتش_باراميتير_ريتش_باراميتير": "rich_click.rich_parameter.RichParameter",
    "ريتش_كليك_ريتش_باراميتير_ريتش_باراميتير_إلى_معلومات_قاموس": "rich_click.rich_parameter.RichParameter.to_info_dict",
    "ريتش_كليك_ريتش_باراميتير_ريتش_باراميتير_جلب_ريتش_تابل_رو": "rich_click.rich_parameter.RichParameter.get_rich_table_row",
    "ريتش_كليك_ريتش_باراميتير_ريتش_باراميتير_جلب_ريتش_هيلب": "rich_click.rich_parameter.RichParameter.get_rich_help",
    "ريتش_كليك_ريتش_باراميتير_ريتش_خيار": "rich_click.rich_parameter.RichOption",
    "ريتش_كليك_ريتش_بانيل_ريتش_بانيل": "rich_click.rich_panel.RichPanel",
    "ريتش_كليك_ريتش_بانيل_ريتش_بانيل_أضف_وبجيكت": "rich_click.rich_panel.RichPanel.add_object",
    "ريتش_كليك_ريتش_بانيل_ريتش_بانيل_إلى_معلومات_قاموس": "rich_click.rich_panel.RichPanel.to_info_dict",
    "ريتش_كليك_ريتش_بانيل_ريتش_بانيل_جلب_بوكس": "rich_click.rich_panel.RichPanel.get_box",
    "ريتش_كليك_ريتش_بانيل_ريتش_بانيل_جلب_تابل": "rich_click.rich_panel.RichPanel.get_table",
    "ريتش_كليك_ريتش_بانيل_ريتش_بانيل_جلب_وبجيكتس": "rich_click.rich_panel.RichPanel.get_objects",
    "ريتش_كليك_ريتش_بانيل_ريتش_بانيل_ريندير": "rich_click.rich_panel.RichPanel.render",
    "ريتش_كليك_ريتش_بانيل_ريتش_بانيل_قائمة_كل_وبجيكتس": "rich_click.rich_panel.RichPanel.list_all_objects",
    "ريتش_كليك_ريتش_بانيل_ريتش_خيار_بانيل": "rich_click.rich_panel.RichOptionPanel",
    "ريتش_كليك_ريتش_بانيل_ريتش_خيار_بانيل_جلب_تابل": "rich_click.rich_panel.RichOptionPanel.get_table",
    "ريتش_كليك_ريتش_بانيل_ريتش_خيار_بانيل_جلب_وبجيكتس": "rich_click.rich_panel.RichOptionPanel.get_objects",
    "ريتش_كليك_ريتش_بانيل_ريتش_خيار_بانيل_ريندير": "rich_click.rich_panel.RichOptionPanel.render",
    "ريتش_كليك_ريتش_بانيل_ريتش_خيار_بانيل_قائمة_كل_وبجيكتس": "rich_click.rich_panel.RichOptionPanel.list_all_objects",
    "ريتش_كليك_ريتش_بانيل_ريتش_كوماند_بانيل": "rich_click.rich_panel.RichCommandPanel",
    "ريتش_كليك_ريتش_بانيل_ريتش_كوماند_بانيل_جلب_تابل": "rich_click.rich_panel.RichCommandPanel.get_table",
    "ريتش_كليك_ريتش_بانيل_ريتش_كوماند_بانيل_جلب_وبجيكتس": "rich_click.rich_panel.RichCommandPanel.get_objects",
    "ريتش_كليك_ريتش_بانيل_ريتش_كوماند_بانيل_ريندير": "rich_click.rich_panel.RichCommandPanel.render",
    "ريتش_كليك_ريتش_بانيل_ريتش_كوماند_بانيل_قائمة_كل_وبجيكتس": "rich_click.rich_panel.RichCommandPanel.list_all_objects",
    "ريتش_كليك_ريتش_بانيل_كونستروكت_بانيلس": "rich_click.rich_panel.construct_panels",
    "ريتش_كليك_ريتش_بوكس_جلب_بوكس": "rich_click.rich_box.get_box",
    "ريتش_كليك_ريتش_كليك_ثيم_جلب_ثيم": "rich_click.rich_click_theme.get_theme",
    "ريتش_كليك_ريتش_كليك_ثيم_ريتش_كليك_ثيم": "rich_click.rich_click_theme.RichClickTheme",
    "ريتش_كليك_ريتش_كليك_ثيم_ريتش_كليك_ثيم_كومبين": "rich_click.rich_click_theme.RichClickTheme.combine",
    "ريتش_كليك_ريتش_كليك_ثيم_ريتش_كليك_ثيم_نوت_فاوند": "rich_click.rich_click_theme.RichClickThemeNotFound",
    "ريتش_كليك_ريتش_كوماند_بريفينت_ينكومباتيبل_وفيريديس": "rich_click.rich_command.prevent_incompatible_overrides",
    "ريتش_كليك_ريتش_كوماند_ريتش_جمّع": "rich_click.rich_command.RichGroup",
    "ريتش_كليك_ريتش_كوماند_ريتش_جمّع_أضف_كوماند": "rich_click.rich_command.RichGroup.add_command",
    "ريتش_كليك_ريتش_كوماند_ريتش_جمّع_أضف_كوماند_إلى_بانيل": "rich_click.rich_command.RichGroup.add_command_to_panel",
    "ريتش_كليك_ريتش_كوماند_ريتش_جمّع_جلب_كوماند": "rich_click.rich_command.RichGroup.get_command",
    "ريتش_كليك_ريتش_كوماند_ريتش_جمّع_جمّع": "rich_click.rich_command.RichGroup.group",
    "ريتش_كليك_ريتش_كوماند_ريتش_جمّع_فورمات_كوماندس": "rich_click.rich_command.RichGroup.format_commands",
    "ريتش_كليك_ريتش_كوماند_ريتش_جمّع_فورمات_هيلب": "rich_click.rich_command.RichGroup.format_help",
    "ريتش_كليك_ريتش_كوماند_ريتش_جمّع_كوماند": "rich_click.rich_command.RichGroup.command",
    "ريتش_كليك_ريتش_كوماند_ريتش_كوماند": "rich_click.rich_command.RichCommand",
    "ريتش_كليك_ريتش_كوماند_ريتش_كوماند_أضف_بانيل": "rich_click.rich_command.RichCommand.add_panel",
    "ريتش_كليك_ريتش_كوماند_ريتش_كوماند_إلى_معلومات_قاموس": "rich_click.rich_command.RichCommand.to_info_dict",
    "ريتش_كليك_ريتش_كوماند_ريتش_كوماند_جلب_ريتش_تابل_رو": "rich_click.rich_command.RichCommand.get_rich_table_row",
    "ريتش_كليك_ريتش_كوماند_ريتش_كوماند_جلب_هيلب_خيار": "rich_click.rich_command.RichCommand.get_help_option",
    "ريتش_كليك_ريتش_كوماند_ريتش_كوماند_فورمات_خيارات": "rich_click.rich_command.RichCommand.format_options",
    "ريتش_كليك_ريتش_كوماند_ريتش_كوماند_فورمات_هيلب": "rich_click.rich_command.RichCommand.format_help",
    "ريتش_كليك_ريتش_كوماند_ريتش_كوماند_فورمات_هيلب_نص": "rich_click.rich_command.RichCommand.format_help_text",
    "ريتش_كليك_ريتش_كوماند_ريتش_كوماند_فورمات_يبيلوج": "rich_click.rich_command.RichCommand.format_epilog",
    "ريتش_كليك_ريتش_كوماند_ريتش_كوماند_كوليكتيون": "rich_click.rich_command.RichCommandCollection",
    "ريتش_كليك_ريتش_كوماند_ريتش_كوماند_كوليكتيون_فورمات_هيلب": "rich_click.rich_command.RichCommandCollection.format_help",
    "ريتش_كليك_ريتش_كوماند_ريتش_كوماند_مين": "rich_click.rich_command.RichCommand.main",
    "ريتش_كليك_ريتش_كونتيكست_جلب_كورينت_كونتيكست": "rich_click.rich_context.get_current_context",
    "ريتش_كليك_ريتش_كونتيكست_ريتش_كونتيكست": "rich_click.rich_context.RichContext",
    "ريتش_كليك_ريتش_كونتيكست_ريتش_كونتيكست_ماك_فورماتير": "rich_click.rich_context.RichContext.make_formatter",
    "ريتش_كليك_ريتش_هيلب_رينديرينج_جلب_باراميتير_ريتش_تابل_رو": "rich_click.rich_help_rendering.get_parameter_rich_table_row",
    "ريتش_كليك_ريتش_هيلب_رينديرينج_جلب_ريتش_هيلب_نص": "rich_click.rich_help_rendering.get_rich_help_text",
    "ريتش_كليك_ريتش_هيلب_رينديرينج_جلب_ريتش_وساج": "rich_click.rich_help_rendering.get_rich_usage",
    "ريتش_كليك_ريتش_هيلب_رينديرينج_جلب_ريتش_يبيلوج": "rich_click.rich_help_rendering.get_rich_epilog",
    "ريتش_كليك_ريتش_هيلب_رينديرينج_جلب_كوماند_ريتش_تابل_رو": "rich_click.rich_help_rendering.get_command_rich_table_row",
    "ريتش_كليك_ريتش_هيلب_رينديرينج_جلب_هيلب_باراميتير": "rich_click.rich_help_rendering.get_help_parameter",
    "ريتش_كليك_ريتش_هيلب_رينديرينج_ريتش_فورمات_خطأ": "rich_click.rich_help_rendering.rich_format_error",
    "ريتش_كليك_ريتش_هيلب_رينديرينج_ريتش_كليك_ريتش_بانيل": "rich_click.rich_help_rendering.RichClickRichPanel",
    "ريتش_كليك_ريتش_هيلب_فورماتير_إنشاء_كونسول": "rich_click.rich_help_formatter.create_console",
    "ريتش_كليك_ريتش_هيلب_فورماتير_ريتش_هيلب_فورماتير": "rich_click.rich_help_formatter.RichHelpFormatter",
    "ريتش_كليك_ريتش_هيلب_فورماتير_ريتش_هيلب_فورماتير_اكتب": "rich_click.rich_help_formatter.RichHelpFormatter.write",
    "ريتش_كليك_ريتش_هيلب_فورماتير_ريتش_هيلب_فورماتير_اكتب_ابورت": "rich_click.rich_help_formatter.RichHelpFormatter.write_abort",
    "ريتش_كليك_ريتش_هيلب_فورماتير_ريتش_هيلب_فورماتير_اكتب_باراجراف": "rich_click.rich_help_formatter.RichHelpFormatter.write_paragraph",
    "ريتش_كليك_ريتش_هيلب_فورماتير_ريتش_هيلب_فورماتير_اكتب_خطأ": "rich_click.rich_help_formatter.RichHelpFormatter.write_error",
    "ريتش_كليك_ريتش_هيلب_فورماتير_ريتش_هيلب_فورماتير_اكتب_دل": "rich_click.rich_help_formatter.RichHelpFormatter.write_dl",
    "ريتش_كليك_ريتش_هيلب_فورماتير_ريتش_هيلب_فورماتير_اكتب_نص": "rich_click.rich_help_formatter.RichHelpFormatter.write_text",
    "ريتش_كليك_ريتش_هيلب_فورماتير_ريتش_هيلب_فورماتير_اكتب_هيدينج": "rich_click.rich_help_formatter.RichHelpFormatter.write_heading",
    "ريتش_كليك_ريتش_هيلب_فورماتير_ريتش_هيلب_فورماتير_اكتب_وساج": "rich_click.rich_help_formatter.RichHelpFormatter.write_usage",
    "ريتش_كليك_ريتش_هيلب_فورماتير_ريتش_هيلب_فورماتير_جيتفالوي": "rich_click.rich_help_formatter.RichHelpFormatter.getvalue",
    "ريتش_كليك_ريتش_هيلب_فورماتير_ريتش_هيلب_فورماتير_ديدينت": "rich_click.rich_help_formatter.RichHelpFormatter.dedent",
    "ريتش_كليك_ريتش_هيلب_فورماتير_ريتش_هيلب_فورماتير_ريتش_نص": "rich_click.rich_help_formatter.RichHelpFormatter.rich_text",
    "ريتش_كليك_ريتش_هيلب_فورماتير_ريتش_هيلب_فورماتير_سيكتيون": "rich_click.rich_help_formatter.RichHelpFormatter.section",
    "ريتش_كليك_ريتش_هيلب_فورماتير_ريتش_هيلب_فورماتير_هيغليغتير": "rich_click.rich_help_formatter.RichHelpFormatter.highlighter",
    "ريتش_كليك_ريتش_هيلب_فورماتير_ريتش_هيلب_فورماتير_يندينت": "rich_click.rich_help_formatter.RichHelpFormatter.indent",
    "ريتش_كليك_ريتش_هيلب_فورماتير_ريتش_هيلب_فورماتير_يندينتاتيون": "rich_click.rich_help_formatter.RichHelpFormatter.indentation",
    "ريتش_كليك_ريتش_هيلب_كونفيجوراتيون_تيرمينال_ويدث_افتراضي": "rich_click.rich_help_configuration.terminal_width_default",
    "ريتش_كليك_ريتش_هيلب_كونفيجوراتيون_ريتش_هيلب_كونفيجوراتيون": "rich_click.rich_help_configuration.RichHelpConfiguration",
    "ريتش_كليك_ريتش_هيلب_كونفيجوراتيون_ريتش_هيلب_كونفيجوراتيون_إلى_ثيم": "rich_click.rich_help_configuration.RichHelpConfiguration.to_theme",
    "ريتش_كليك_ريتش_هيلب_كونفيجوراتيون_ريتش_هيلب_كونفيجوراتيون_ابلي_ثيم": "rich_click.rich_help_configuration.RichHelpConfiguration.apply_theme",
    "ريتش_كليك_ريتش_هيلب_كونفيجوراتيون_ريتش_هيلب_كونفيجوراتيون_حمّل_فروم_جلوبالس": "rich_click.rich_help_configuration.RichHelpConfiguration.load_from_globals",
    "ريتش_كليك_ريتش_هيلب_كونفيجوراتيون_ريتش_هيلب_كونفيجوراتيون_فرّغ_إلى_جلوبالس": "rich_click.rich_help_configuration.RichHelpConfiguration.dump_to_globals",
    "ريتش_كليك_ريتش_هيلب_كونفيجوراتيون_فروم_ثيم": "rich_click.rich_help_configuration.FromTheme",
    "ريتش_كليك_ريتش_هيلب_كونفيجوراتيون_فروم_ثيم_جلب_افتراضي": "rich_click.rich_help_configuration.FromTheme.get_default",
    "ريتش_كليك_ريتش_هيلب_كونفيجوراتيون_فورك_تيرمينال_افتراضي": "rich_click.rich_help_configuration.force_terminal_default",
    "ريتش_كليك_كلي_قائمة_ثيميس": "rich_click.cli.list_themes",
    "ريتش_كليك_كلي_ينتري_بوينتس": "rich_click.cli.entry_points",
    "ريتش_كليك_وتيلس_تروثي": "rich_click.utils.truthy",
    "ريتش_كليك_وتيلس_خيار_جمّع_قاموس": "rich_click.utils.OptionGroupDict",
    "ريتش_كليك_وتيلس_كوماند_جمّع_قاموس": "rich_click.utils.CommandGroupDict",
    "ريتش_كليك_وتيلس_ميثود_يس_فروم_سوبكلاس_من": "rich_click.utils.method_is_from_subclass_of",
}

RICH_CLICK_CONSTS = {
    "ريتش_كليك_باتش_TYPE_تشيكينج": "rich_click.patch.TYPE_CHECKING",
    "ريتش_كليك_ديكوراتورس_TYPE_تشيكينج": "rich_click.decorators.TYPE_CHECKING",
    "ريتش_كليك_ريتش_باراميتير_TYPE_تشيكينج": "rich_click.rich_parameter.TYPE_CHECKING",
    "ريتش_كليك_ريتش_بانيل_TYPE_تشيكينج": "rich_click.rich_panel.TYPE_CHECKING",
    "ريتش_كليك_ريتش_كليك_ALIGN_خيارات_PANEL": "rich_click.rich_click.ALIGN_OPTIONS_PANEL",
    "ريتش_كليك_ريتش_كليك_ALIGN_كوماندس_PANEL": "rich_click.rich_click.ALIGN_COMMANDS_PANEL",
    "ريتش_كليك_ريتش_كليك_ALIGN_يرورس_PANEL": "rich_click.rich_click.ALIGN_ERRORS_PANEL",
    "ريتش_كليك_ريتش_كليك_COLOR_سيستيم": "rich_click.rich_click.COLOR_SYSTEM",
    "ريتش_كليك_ريتش_كليك_GROUP_ارجومينتس_خيارات": "rich_click.rich_click.GROUP_ARGUMENTS_OPTIONS",
    "ريتش_كليك_ريتش_كليك_STYLE_ابورتيد": "rich_click.rich_click.STYLE_ABORTED",
    "ريتش_كليك_ريتش_كليك_STYLE_خيارات_TABLE_PAD_EDGE": "rich_click.rich_click.STYLE_OPTIONS_TABLE_PAD_EDGE",
    "ريتش_كليك_ريتش_كليك_STYLE_خيارات_TABLE_SHOW_LINES": "rich_click.rich_click.STYLE_OPTIONS_TABLE_SHOW_LINES",
    "ريتش_كليك_ريتش_كليك_STYLE_خيارات_TABLE_ليدينج": "rich_click.rich_click.STYLE_OPTIONS_TABLE_LEADING",
    "ريتش_كليك_ريتش_كليك_STYLE_كوماندس_TABLE_PAD_EDGE": "rich_click.rich_click.STYLE_COMMANDS_TABLE_PAD_EDGE",
    "ريتش_كليك_ريتش_كليك_STYLE_كوماندس_TABLE_SHOW_LINES": "rich_click.rich_click.STYLE_COMMANDS_TABLE_SHOW_LINES",
    "ريتش_كليك_ريتش_كليك_STYLE_كوماندس_TABLE_ليدينج": "rich_click.rich_click.STYLE_COMMANDS_TABLE_LEADING",
    "ريتش_كليك_ريتش_كليك_TYPE_تشيكينج": "rich_click.rich_click.TYPE_CHECKING",
    "ريتش_كليك_ريتش_كليك_USE_CLICK_SHORT_HELP": "rich_click.rich_click.USE_CLICK_SHORT_HELP",
    "ريتش_كليك_ريتش_كليك_ابورتيد_TEXT": "rich_click.rich_click.ABORTED_TEXT",
    "ريتش_كليك_ريتش_كليك_ارجومينتس_PANEL_TITLE": "rich_click.rich_click.ARGUMENTS_PANEL_TITLE",
    "ريتش_كليك_ريتش_كليك_افتراضي_بانيلس_FIRST": "rich_click.rich_click.DEFAULT_PANELS_FIRST",
    "ريتش_كليك_ريتش_كليك_بادينج_هيلبتيكست_FIRST_LINE": "rich_click.rich_click.PADDING_HELPTEXT_FIRST_LINE",
    "ريتش_كليك_ريتش_كليك_بادينج_هيلبتيكست_ديبريكاتيد": "rich_click.rich_click.PADDING_HELPTEXT_DEPRECATED",
    "ريتش_كليك_ريتش_كليك_ثيم_TYPE_تشيكينج": "rich_click.rich_click_theme.TYPE_CHECKING",
    "ريتش_كليك_ريتش_كليك_خيارات_PANEL_TITLE": "rich_click.rich_click.OPTIONS_PANEL_TITLE",
    "ريتش_كليك_ريتش_كليك_كوماندس_PANEL_TITLE": "rich_click.rich_click.COMMANDS_PANEL_TITLE",
    "ريتش_كليك_ريتش_كليك_كوماندس_قبل_خيارات": "rich_click.rich_click.COMMANDS_BEFORE_OPTIONS",
    "ريتش_كليك_ريتش_كليك_هيلبتيكست_SHOW_الياسيس": "rich_click.rich_click.HELPTEXT_SHOW_ALIASES",
    "ريتش_كليك_ريتش_كليك_هيلبتيكست_الياسيس_نص": "rich_click.rich_click.HELPTEXT_ALIASES_STRING",
    "ريتش_كليك_ريتش_كليك_يرورس_PANEL_TITLE": "rich_click.rich_click.ERRORS_PANEL_TITLE",
    "ريتش_كليك_ريتش_كليك_ينابل_THEME_ENV_VAR": "rich_click.rich_click.ENABLE_THEME_ENV_VAR",
    "ريتش_كليك_ريتش_كوماند_TYPE_تشيكينج": "rich_click.rich_command.TYPE_CHECKING",
    "ريتش_كليك_ريتش_كوماند_وفيريديس_GUARD": "rich_click.rich_command.OVERRIDES_GUARD",
    "ريتش_كليك_ريتش_كونتيكست_TYPE_تشيكينج": "rich_click.rich_context.TYPE_CHECKING",
    "ريتش_كليك_ريتش_هيلب_رينديرينج_CLICK_IS_فيرسيون_80": "rich_click.rich_help_rendering.CLICK_IS_VERSION_80",
    "ريتش_كليك_ريتش_هيلب_رينديرينج_CLICK_IS_قبل_فيرسيون_82": "rich_click.rich_help_rendering.CLICK_IS_BEFORE_VERSION_82",
    "ريتش_كليك_ريتش_هيلب_رينديرينج_TYPE_تشيكينج": "rich_click.rich_help_rendering.TYPE_CHECKING",
    "ريتش_كليك_ريتش_هيلب_فورماتير_TYPE_تشيكينج": "rich_click.rich_help_formatter.TYPE_CHECKING",
    "ريتش_كليك_ريتش_هيلب_كونفيجوراتيون_TYPE_تشيكينج": "rich_click.rich_help_configuration.TYPE_CHECKING",
    "ريتش_كليك_كلي_ديسابل_وارنينجس_NOTE": "rich_click.cli.DISABLE_WARNINGS_NOTE",
    "ريتش_كليك_وتيلس_TYPE_تشيكينج": "rich_click.utils.TYPE_CHECKING",
}

IMPORT_MODULES = ['rich_click', 'rich_click.cli', 'rich_click.decorators', 'rich_click.patch', 'rich_click.rich_box', 'rich_click.rich_click', 'rich_click.rich_click_theme', 'rich_click.rich_command', 'rich_click.rich_context', 'rich_click.rich_help_configuration', 'rich_click.rich_help_formatter', 'rich_click.rich_help_rendering', 'rich_click.rich_panel', 'rich_click.rich_parameter', 'rich_click.utils']
IMPORT_CHECK = r"(?<![\w.])(?:rich_click)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RICH_CLICK_HELP = [
    "# rich_click - واجهات click بتنسيق rich",
]

_RICH_CLICK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rich_click_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RICH_CLICK_CONSTS:
        return RICH_CLICK_CONSTS[word]
    if word in RICH_CLICK_FUNCS:
        return RICH_CLICK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RICH_CLICK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RICH_CLICK_TOKEN.sub(_rich_click_replace, text)
