"""مولّد تلقائياً — مكتبة memray لـ APL.

محلل ذاكرة بايثون.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية memray، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MEMRAY_FUNCS = {
    "ميمراي_ريبورتيرس_أساس_ريبورتير": "memray.reporters.BaseReporter",
    "ميمراي_ريبورتيرس_أساس_ريبورتير_ريندير": "memray.reporters.BaseReporter.render",
    "ميمراي_ريبورتيرس_إحصاءات_إحصاءات_ريبورتير": "memray.reporters.stats.StatsReporter",
    "ميمراي_ريبورتيرس_إحصاءات_إحصاءات_ريبورتير_ريندير": "memray.reporters.stats.StatsReporter.render",
    "ميمراي_ريبورتيرس_إحصاءات_جلب_هيستوجرام_داتابينس": "memray.reporters.stats.get_histogram_databins",
    "ميمراي_ريبورتيرس_إحصاءات_دراو_هيستوجرام": "memray.reporters.stats.draw_histogram",
    "ميمراي_ريبورتيرس_إحصاءات_ديسكريب_هيستوجرام_داتابينس": "memray.reporters.stats.describe_histogram_databins",
    "ميمراي_ريبورتيرس_تابل_تابل_ريبورتير": "memray.reporters.table.TableReporter",
    "ميمراي_ريبورتيرس_تابل_تابل_ريبورتير_ريندير": "memray.reporters.table.TableReporter.render",
    "ميمراي_ريبورتيرس_تابل_تابل_ريبورتير_فروم_سنابشوت": "memray.reporters.table.TableReporter.from_snapshot",
    "ميمراي_ريبورتيرس_ترانسفورم_ترانسفورم_ريبورتير": "memray.reporters.transform.TransformReporter",
    "ميمراي_ريبورتيرس_ترانسفورم_ترانسفورم_ريبورتير_ريندير": "memray.reporters.transform.TransformReporter.render",
    "ميمراي_ريبورتيرس_ترانسفورم_ترانسفورم_ريبورتير_ريندير_اس_جبروف_2_دوت": "memray.reporters.transform.TransformReporter.render_as_gprof2dot",
    "ميمراي_ريبورتيرس_ترانسفورم_ترانسفورم_ريبورتير_ريندير_اس_سبيدسكوب": "memray.reporters.transform.TransformReporter.render_as_speedscope",
    "ميمراي_ريبورتيرس_ترانسفورم_ترانسفورم_ريبورتير_ريندير_اس_كسف": "memray.reporters.transform.TransformReporter.render_as_csv",
    "ميمراي_ريبورتيرس_تري_تري_اب": "memray.reporters.tree.TreeApp",
    "ميمراي_ريبورتيرس_تري_تري_اب_عند_ماونت": "memray.reporters.tree.TreeApp.on_mount",
    "ميمراي_ريبورتيرس_تري_تري_ريبورتير": "memray.reporters.tree.TreeReporter",
    "ميمراي_ريبورتيرس_تري_تري_ريبورتير_جلب_اب": "memray.reporters.tree.TreeReporter.get_app",
    "ميمراي_ريبورتيرس_تري_تري_ريبورتير_ريندير": "memray.reporters.tree.TreeReporter.render",
    "ميمراي_ريبورتيرس_تري_تري_ريبورتير_فروم_سنابشوت": "memray.reporters.tree.TreeReporter.from_snapshot",
    "ميمراي_ريبورتيرس_تري_تري_سكرين": "memray.reporters.tree.TreeScreen",
    "ميمراي_ريبورتيرس_تري_تري_سكرين_أضف_تشيلدرين": "memray.reporters.tree.TreeScreen.add_children",
    "ميمراي_ريبورتيرس_تري_تري_سكرين_أضف_يليديد_لوكاتيونس_نود": "memray.reporters.tree.TreeScreen.add_elided_locations_node",
    "ميمراي_ريبورتيرس_تري_تري_سكرين_اكتيون_توجل_ونينتيريستينج": "memray.reporters.tree.TreeScreen.action_toggle_uninteresting",
    "ميمراي_ريبورتيرس_تري_تري_سكرين_اكتيون_توجل_يمبورت_سيستيم": "memray.reporters.tree.TreeScreen.action_toggle_import_system",
    "ميمراي_ريبورتيرس_تري_تري_سكرين_اكتيون_يكسباند_لينير_جمّع": "memray.reporters.tree.TreeScreen.action_expand_linear_group",
    "ميمراي_ريبورتيرس_تري_تري_سكرين_ريبوبولات_تري": "memray.reporters.tree.TreeScreen.repopulate_tree",
    "ميمراي_ريبورتيرس_تري_تري_سكرين_ريوريت_بيندينجس": "memray.reporters.tree.TreeScreen.rewrite_bindings",
    "ميمراي_ريبورتيرس_تري_تري_سكرين_فرام_نص": "memray.reporters.tree.TreeScreen.frame_text",
    "ميمراي_ريبورتيرس_تري_تري_سكرين_كومبوس": "memray.reporters.tree.TreeScreen.compose",
    "ميمراي_ريبورتيرس_تري_تري_سكرين_يكسباند_أول_تشيلد": "memray.reporters.tree.TreeScreen.expand_first_child",
    "ميمراي_ريبورتيرس_تري_فرام": "memray.reporters.tree.Frame",
    "ميمراي_ريبورتيرس_تري_فرام_تري": "memray.reporters.tree.FrameTree",
    "ميمراي_ريبورتيرس_تري_فرام_تري_عند_تري_نود_سيليكتيد": "memray.reporters.tree.FrameTree.on_tree_node_selected",
    "ميمراي_ريبورتيرس_تري_فرام_تري_عند_تري_نود_هيغليغتيد": "memray.reporters.tree.FrameTree.on_tree_node_highlighted",
    "ميمراي_ريبورتيرس_تري_فرام_ديتيل_سكرين": "memray.reporters.tree.FrameDetailScreen",
    "ميمراي_ريبورتيرس_تري_فرام_ديتيل_سكرين_حدّث_نص_اري": "memray.reporters.tree.FrameDetailScreen.update_text_area",
    "ميمراي_ريبورتيرس_تري_فرام_ديتيل_سكرين_عند_ماونت": "memray.reporters.tree.FrameDetailScreen.on_mount",
    "ميمراي_ريبورتيرس_تري_فرام_ديتيل_سكرين_كومبوس": "memray.reporters.tree.FrameDetailScreen.compose",
    "ميمراي_ريبورتيرس_تري_فرام_ديتيل_سكرين_واتش_فرام": "memray.reporters.tree.FrameDetailScreen.watch_frame",
    "ميمراي_ريبورتيرس_تري_نود_يس_نوت_يمبورت_سيستيم": "memray.reporters.tree.node_is_not_import_system",
    "ميمراي_ريبورتيرس_تري_نود_يس_ينتيريستينج": "memray.reporters.tree.node_is_interesting",
    "ميمراي_ريبورتيرس_تري_يليديد_لوكاتيونس": "memray.reporters.tree.ElidedLocations",
    "ميمراي_ريبورتيرس_توي_TUI": "memray.reporters.tui.TUI",
    "ميمراي_ريبورتيرس_توي_TUI_اب": "memray.reporters.tui.TUIApp",
    "ميمراي_ريبورتيرس_توي_TUI_اب_عند_ريسيز": "memray.reporters.tui.TUIApp.on_resize",
    "ميمراي_ريبورتيرس_توي_TUI_اب_عند_سنابشوت_فيتشيد": "memray.reporters.tui.TUIApp.on_snapshot_fetched",
    "ميمراي_ريبورتيرس_توي_TUI_اب_عند_ماونت": "memray.reporters.tui.TUIApp.on_mount",
    "ميمراي_ريبورتيرس_توي_TUI_اب_عند_ونماونت": "memray.reporters.tui.TUIApp.on_unmount",
    "ميمراي_ريبورتيرس_توي_TUI_اكتيون_التالي_ثريد": "memray.reporters.tui.TUI.action_next_thread",
    "ميمراي_ريبورتيرس_توي_TUI_اكتيون_بريفياوس_ثريد": "memray.reporters.tui.TUI.action_previous_thread",
    "ميمراي_ريبورتيرس_توي_TUI_اكتيون_توجل_باوس": "memray.reporters.tui.TUI.action_toggle_pause",
    "ميمراي_ريبورتيرس_توي_TUI_اكتيون_توجل_ميرج_ثريدس": "memray.reporters.tui.TUI.action_toggle_merge_threads",
    "ميمراي_ريبورتيرس_توي_TUI_اكتيون_رتّب": "memray.reporters.tui.TUI.action_sort",
    "ميمراي_ريبورتيرس_توي_TUI_اكتيون_سكرول_جريد": "memray.reporters.tui.TUI.action_scroll_grid",
    "ميمراي_ريبورتيرس_توي_TUI_حدّث_رتّب_مفتاح": "memray.reporters.tui.TUI.update_sort_key",
    "ميمراي_ريبورتيرس_توي_TUI_حدّث_لابيل": "memray.reporters.tui.TUI.update_label",
    "ميمراي_ريبورتيرس_توي_TUI_ديسبلي_سنابشوت": "memray.reporters.tui.TUI.display_snapshot",
    "ميمراي_ريبورتيرس_توي_TUI_ريوريت_بيندينجس": "memray.reporters.tui.TUI.rewrite_bindings",
    "ميمراي_ريبورتيرس_توي_TUI_كومبوس": "memray.reporters.tui.TUI.compose",
    "ميمراي_ريبورتيرس_توي_TUI_واتش_باوسيد": "memray.reporters.tui.TUI.watch_paused",
    "ميمراي_ريبورتيرس_توي_TUI_واتش_ثريد_يدكس": "memray.reporters.tui.TUI.watch_thread_idx",
    "ميمراي_ريبورتيرس_توي_TUI_واتش_ثريدس": "memray.reporters.tui.TUI.watch_threads",
    "ميمراي_ريبورتيرس_توي_TUI_واتش_ديسكونيكتيد": "memray.reporters.tui.TUI.watch_disconnected",
    "ميمراي_ريبورتيرس_توي_TUI_واتش_سنابشوت": "memray.reporters.tui.TUI.watch_snapshot",
    "ميمراي_ريبورتيرس_توي_الوكاتيون_تابل": "memray.reporters.tui.AllocationTable",
    "ميمراي_ريبورتيرس_توي_الوكاتيون_تابل_بوبولات_تابل": "memray.reporters.tui.AllocationTable.populate_table",
    "ميمراي_ريبورتيرس_توي_الوكاتيون_تابل_جلب_هيدينج": "memray.reporters.tui.AllocationTable.get_heading",
    "ميمراي_ريبورتيرس_توي_الوكاتيون_تابل_كومبوس": "memray.reporters.tui.AllocationTable.compose",
    "ميمراي_ريبورتيرس_توي_الوكاتيون_تابل_واتش_رتّب_كولومن_يد": "memray.reporters.tui.AllocationTable.watch_sort_column_id",
    "ميمراي_ريبورتيرس_توي_الوكاتيون_تابل_واتش_سنابشوت": "memray.reporters.tui.AllocationTable.watch_snapshot",
    "ميمراي_ريبورتيرس_توي_الوكاتيون_تابل_واتش_كورينت_ثريد": "memray.reporters.tui.AllocationTable.watch_current_thread",
    "ميمراي_ريبورتيرس_توي_الوكاتيون_تابل_واتش_ميرج_ثريدس": "memray.reporters.tui.AllocationTable.watch_merge_threads",
    "ميمراي_ريبورتيرس_توي_حدّث_ثريد": "memray.reporters.tui.UpdateThread",
    "ميمراي_ريبورتيرس_توي_حدّث_ثريد_ستشيدول_حدّث": "memray.reporters.tui.UpdateThread.schedule_update",
    "ميمراي_ريبورتيرس_توي_حدّث_ثريد_شغّل": "memray.reporters.tui.UpdateThread.run",
    "ميمراي_ريبورتيرس_توي_حدّث_ثريد_كانسيل": "memray.reporters.tui.UpdateThread.cancel",
    "ميمراي_ريبورتيرس_توي_سنابشوت": "memray.reporters.tui.Snapshot",
    "ميمراي_ريبورتيرس_توي_سنابشوت_فيتشيد": "memray.reporters.tui.SnapshotFetched",
    "ميمراي_ريبورتيرس_توي_سورتابل_نص": "memray.reporters.tui.SortableText",
    "ميمراي_ريبورتيرس_توي_ميموري_جراف": "memray.reporters.tui.MemoryGraph",
    "ميمراي_ريبورتيرس_توي_ميموري_جراف_أضف_قيمة": "memray.reporters.tui.MemoryGraph.add_value",
    "ميمراي_ريبورتيرس_توي_ميموري_جراف_ريندير_سطر": "memray.reporters.tui.MemoryGraph.render_line",
    "ميمراي_ريبورتيرس_توي_هيدير": "memray.reporters.tui.Header",
    "ميمراي_ريبورتيرس_توي_هيدير_كومبوس": "memray.reporters.tui.Header.compose",
    "ميمراي_ريبورتيرس_توي_هيدير_واتش_آخر_حدّث": "memray.reporters.tui.Header.watch_last_update",
    "ميمراي_ريبورتيرس_توي_هيدير_واتش_ن_سامبليس": "memray.reporters.tui.Header.watch_n_samples",
    "ميمراي_ريبورتيرس_توي_وقت_ديسبلي": "memray.reporters.tui.TimeDisplay",
    "ميمراي_ريبورتيرس_توي_وقت_ديسبلي_عند_ماونت": "memray.reporters.tui.TimeDisplay.on_mount",
    "ميمراي_ريبورتيرس_تيمبلاتيس_جلب_ريبورت_تيتل": "memray.reporters.templates.get_report_title",
    "ميمراي_ريبورتيرس_تيمبلاتيس_ريندير_ريبورت": "memray.reporters.templates.render_report",
    "ميمراي_ريبورتيرس_سوماري_سوماري_ريبورتير": "memray.reporters.summary.SummaryReporter",
    "ميمراي_ريبورتيرس_سوماري_سوماري_ريبورتير_ريندير": "memray.reporters.summary.SummaryReporter.render",
    "ميمراي_ريبورتيرس_سوماري_سوماري_ريبورتير_فروم_سنابشوت": "memray.reporters.summary.SummaryReporter.from_snapshot",
    "ميمراي_ريبورتيرس_فرام_تولس_ساورك_سطر_فروم_فرام": "memray.reporters.frame_tools.source_line_from_frame",
    "ميمراي_ريبورتيرس_فرام_تولس_يس_فرام_فروم_يمبورت_سيستيم": "memray.reporters.frame_tools.is_frame_from_import_system",
    "ميمراي_ريبورتيرس_فرام_تولس_يس_فرام_ينتيريستينج": "memray.reporters.frame_tools.is_frame_interesting",
    "ميمراي_ريبورتيرس_فرام_تولس_يس_كبيثون_ينتيرنال": "memray.reporters.frame_tools.is_cpython_internal",
    "ميمراي_ريبورتيرس_فلاميجراف_إنشاء_فراميجراف_نود_فروم_ستاك_فرام": "memray.reporters.flamegraph.create_framegraph_node_from_stack_frame",
    "ميمراي_ريبورتيرس_فلاميجراف_ريكورد_بيانات": "memray.reporters.flamegraph.RecordData",
    "ميمراي_ريبورتيرس_فلاميجراف_فرام_نود_قاموس": "memray.reporters.flamegraph.FrameNodeDict",
    "ميمراي_ريبورتيرس_فلاميجراف_فلام_جراف_ريبورتير": "memray.reporters.flamegraph.FlameGraphReporter",
    "ميمراي_ريبورتيرس_فلاميجراف_فلام_جراف_ريبورتير_جينيرات_فراميس": "memray.reporters.flamegraph.FlameGraphReporter.generate_frames",
    "ميمراي_ريبورتيرس_فلاميجراف_فلام_جراف_ريبورتير_جينيرات_نوديس": "memray.reporters.flamegraph.FlameGraphReporter.generate_nodes",
    "ميمراي_ريبورتيرس_فلاميجراف_فلام_جراف_ريبورتير_ريندير": "memray.reporters.flamegraph.FlameGraphReporter.render",
    "ميمراي_ريبورتيرس_فلاميجراف_فلام_جراف_ريبورتير_فروم_تيمبورال_سنابشوت": "memray.reporters.flamegraph.FlameGraphReporter.from_temporal_snapshot",
    "ميمراي_ريبورتيرس_فلاميجراف_فلام_جراف_ريبورتير_فروم_سنابشوت": "memray.reporters.flamegraph.FlameGraphReporter.from_snapshot",
    "ميمراي_ريبورتيرس_فلاميجراف_فلام_جراف_نود_قاموس": "memray.reporters.flamegraph.FlameGraphNodeDict",
    "ميمراي_ريبورتيرس_فلاميجراف_نص_ريجيستري": "memray.reporters.flamegraph.StringRegistry",
    "ميمراي_ريبورتيرس_فلاميجراف_نص_ريجيستري_ريجيستير": "memray.reporters.flamegraph.StringRegistry.register",
    "ميمراي_ريبورتيرس_كومون_اجريجات_الوكاتيونس": "memray.reporters.common.aggregate_allocations",
    "ميمراي_ريبورتيرس_كومون_الوكاتيون_ينتري": "memray.reporters.common.AllocationEntry",
    "ميمراي_ريبورتيرس_كومون_فورمات_ثريد_اسم": "memray.reporters.common.format_thread_name",
    "ميمراي_ريبورتيرس_كومون_لوكاتيون": "memray.reporters.common.Location",
    "ميمراي_ريبورتيرس_مودول_تولس_جلب_بيثون_مسار_معلومات": "memray.reporters.module_tools.get_python_path_info",
    "ميمراي_ريبورتيرس_مودول_تولس_مسار_معلومات": "memray.reporters.module_tools.PathInfo",
    "ميمراي_ريبورتيرس_مودول_تولس_مودول_ريسولفير": "memray.reporters.module_tools.ModuleResolver",
    "ميمراي_ريبورتيرس_مودول_تولس_مودول_ريسولفير_جلب_مودول_فور_ستاك": "memray.reporters.module_tools.ModuleResolver.get_module_for_stack",
    "ميمراي_ريبورتيرس_مودول_تولس_مودول_ريسولفير_يكستراكت_مودول_اسم_اند_نوع": "memray.reporters.module_tools.ModuleResolver.extract_module_name_and_type",
    "ميمراي_كوماندس_إحصاءات_إحصاءات_كوماند": "memray.commands.stats.StatsCommand",
    "ميمراي_كوماندس_إحصاءات_إحصاءات_كوماند_شغّل": "memray.commands.stats.StatsCommand.run",
    "ميمراي_كوماندس_اتاتش_اتاتش_كوماند": "memray.commands.attach.AttachCommand",
    "ميمراي_كوماندس_اتاتش_اتاتش_كوماند_شغّل": "memray.commands.attach.AttachCommand.run",
    "ميمراي_كوماندس_اتاتش_خطأ_ريدير_ثريد": "memray.commands.attach.ErrorReaderThread",
    "ميمراي_كوماندس_اتاتش_خطأ_ريدير_ثريد_شغّل": "memray.commands.attach.ErrorReaderThread.run",
    "ميمراي_كوماندس_اتاتش_ديبوجير_افيلابل": "memray.commands.attach.debugger_available",
    "ميمراي_كوماندس_اتاتش_ديبوجير_ينجيكت": "memray.commands.attach.debugger_inject",
    "ميمراي_كوماندس_اتاتش_ديتاتش_كوماند": "memray.commands.attach.DetachCommand",
    "ميمراي_كوماندس_اتاتش_ديتاتش_كوماند_شغّل": "memray.commands.attach.DetachCommand.run",
    "ميمراي_كوماندس_اتاتش_ريكفال": "memray.commands.attach.recvall",
    "ميمراي_كوماندس_اتاتش_ريموت_يكسيك_ينجيكت": "memray.commands.attach.remote_exec_inject",
    "ميمراي_كوماندس_اتاتش_ينجيكت": "memray.commands.attach.inject",
    "ميمراي_كوماندس_بارس_بارس_كوماند": "memray.commands.parse.ParseCommand",
    "ميمراي_كوماندس_بارس_بارس_كوماند_شغّل": "memray.commands.parse.ParseCommand.run",
    "ميمراي_كوماندس_تابل_تابل_كوماند": "memray.commands.table.TableCommand",
    "ميمراي_كوماندس_ترانسفورم_ترانسفورم_كوماند": "memray.commands.transform.TransformCommand",
    "ميمراي_كوماندس_ترانسفورم_ترانسفورم_كوماند_بوست_شغّل_جبروف_2_دوت": "memray.commands.transform.TransformCommand.post_run_gprof2dot",
    "ميمراي_كوماندس_ترانسفورم_ترانسفورم_كوماند_شغّل": "memray.commands.transform.TransformCommand.run",
    "ميمراي_كوماندس_تري_تري_كوماند": "memray.commands.tree.TreeCommand",
    "ميمراي_كوماندس_تري_تري_كوماند_شغّل": "memray.commands.tree.TreeCommand.run",
    "ميمراي_كوماندس_ديتيرمين_تسجيل_ليفيل_فروم_فيربوسيتي": "memray.commands.determine_logging_level_from_verbosity",
    "ميمراي_كوماندس_سوماري_سوماري_كوماند": "memray.commands.summary.SummaryCommand",
    "ميمراي_كوماندس_سوماري_سوماري_كوماند_شغّل": "memray.commands.summary.SummaryCommand.run",
    "ميمراي_كوماندس_شغّل_شغّل_كوماند": "memray.commands.run.RunCommand",
    "ميمراي_كوماندس_شغّل_شغّل_كوماند_شغّل": "memray.commands.run.RunCommand.run",
    "ميمراي_كوماندس_شغّل_شغّل_كوماند_فاليدات_تارجيت_ملف": "memray.commands.run.RunCommand.validate_target_file",
    "ميمراي_كوماندس_فلاميجراف_فلاميجراف_كوماند": "memray.commands.flamegraph.FlamegraphCommand",
    "ميمراي_كوماندس_كومون_تيمبورال_ريبورتير_فاكتوري": "memray.commands.common.TemporalReporterFactory",
    "ميمراي_كوماندس_كومون_ريبورتير_فاكتوري": "memray.commands.common.ReporterFactory",
    "ميمراي_كوماندس_كومون_هيغ_واتيرمارك_كوماند": "memray.commands.common.HighWatermarkCommand",
    "ميمراي_كوماندس_كومون_هيغ_واتيرمارك_كوماند_اكتب_ريبورت": "memray.commands.common.HighWatermarkCommand.write_report",
    "ميمراي_كوماندس_كومون_هيغ_واتيرمارك_كوماند_ديتيرمين_اوتبوت_فيلينام": "memray.commands.common.HighWatermarkCommand.determine_output_filename",
    "ميمراي_كوماندس_كومون_هيغ_واتيرمارك_كوماند_شغّل": "memray.commands.common.HighWatermarkCommand.run",
    "ميمراي_كوماندس_كومون_هيغ_واتيرمارك_كوماند_فاليدات_فيليناميس": "memray.commands.common.HighWatermarkCommand.validate_filenames",
    "ميمراي_كوماندس_كومون_وارن_يف_ملف_يس_نوت_اجريجاتيد_اند_يس_تو_بيج": "memray.commands.common.warn_if_file_is_not_aggregated_and_is_too_big",
    "ميمراي_كوماندس_كومون_وارن_يف_نوت_يناوغ_سيمبولس": "memray.commands.common.warn_if_not_enough_symbols",
    "ميمراي_كوماندس_كومون_ينسور_كابتور_سوبورتس_ريبورت": "memray.commands.common.ensure_capture_supports_report",
    "ميمراي_كوماندس_ليف_ليف_كوماند": "memray.commands.live.LiveCommand",
    "ميمراي_كوماندس_ليف_ليف_كوماند_بدء_ليف_ينتيرفاك": "memray.commands.live.LiveCommand.start_live_interface",
    "ميمراي_كوماندس_ليف_ليف_كوماند_شغّل": "memray.commands.live.LiveCommand.run",
    "ميمراي_كوماندس_مين": "memray.commands.main",
}

MEMRAY_CONSTS = {
    "ميمراي_ريبورتيرس_تري_MAX_ستاكس": "memray.reporters.tree.MAX_STACKS",
    "ميمراي_ريبورتيرس_تري_تري_سكرين_CSS_PATH": "memray.reporters.tree.TreeScreen.CSS_PATH",
    "ميمراي_ريبورتيرس_توي_MAX_ميموري_RATIO": "memray.reporters.tui.MAX_MEMORY_RATIO",
    "ميمراي_ريبورتيرس_توي_TUI_CSS_PATH": "memray.reporters.tui.TUI.CSS_PATH",
    "ميمراي_ريبورتيرس_توي_TUI_اب_CSS_PATH": "memray.reporters.tui.TUIApp.CSS_PATH",
    "ميمراي_ريبورتيرس_توي_الوكاتيون_تابل_افتراضي_CSS": "memray.reporters.tui.AllocationTable.DEFAULT_CSS",
    "ميمراي_ريبورتيرس_سوماري_MAX_ميموري_RATIO": "memray.reporters.summary.MAX_MEMORY_RATIO",
    "ميمراي_ريبورتيرس_سوماري_افتراضي_تيرمينال_LINES": "memray.reporters.summary.DEFAULT_TERMINAL_LINES",
    "ميمراي_ريبورتيرس_سوماري_سوماري_ريبورتير_N_كولومنس": "memray.reporters.summary.SummaryReporter.N_COLUMNS",
    "ميمراي_ريبورتيرس_فلاميجراف_MAX_ستاكس": "memray.reporters.flamegraph.MAX_STACKS",
    "ميمراي_كوماندس_اتاتش_RTLD_NOW": "memray.commands.attach.RTLD_NOW",
    "ميمراي_كوماندس_اتاتش_RTLD_افتراضي": "memray.commands.attach.RTLD_DEFAULT",
    "ميمراي_كوماندس_اتاتش_بيلود": "memray.commands.attach.PAYLOAD",
}

IMPORT_MODULES = ['memray', 'memray.commands', 'memray.commands.attach', 'memray.commands.common', 'memray.commands.flamegraph', 'memray.commands.live', 'memray.commands.parse', 'memray.commands.run', 'memray.commands.stats', 'memray.commands.summary', 'memray.commands.table', 'memray.commands.transform', 'memray.commands.tree', 'memray.reporters', 'memray.reporters.common', 'memray.reporters.flamegraph', 'memray.reporters.frame_tools', 'memray.reporters.module_tools', 'memray.reporters.stats', 'memray.reporters.summary', 'memray.reporters.table', 'memray.reporters.templates', 'memray.reporters.transform', 'memray.reporters.tree', 'memray.reporters.tui']
IMPORT_CHECK = r"(?<![\w.])(?:memray)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MEMRAY_HELP = [
    "# memray - محلل ذاكرة بايثون",
]

_MEMRAY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _memray_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MEMRAY_CONSTS:
        return MEMRAY_CONSTS[word]
    if word in MEMRAY_FUNCS:
        return MEMRAY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MEMRAY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MEMRAY_TOKEN.sub(_memray_replace, text)
