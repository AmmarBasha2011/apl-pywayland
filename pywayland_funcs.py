"""مولّد تلقائياً — مكتبة pywayland لـ APL.

مكتبة pywayland للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pywayland، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYWAYLAND_FUNCS = {
    "بيويلاند_بروتوكول_كور_ارجومينت_ارجومينت": "pywayland.protocol_core.argument.Argument",
    "بيويلاند_بروتوكول_كور_بروكسي_بروكسي": "pywayland.protocol_core.proxy.Proxy",
    "بيويلاند_بروتوكول_كور_بروكسي_بروكسي_ديستروي": "pywayland.protocol_core.proxy.Proxy.destroy",
    "بيويلاند_بروتوكول_كور_جلوبالس_جلوبال": "pywayland.protocol_core.globals.Global",
    "بيويلاند_بروتوكول_كور_جلوبالس_جلوبال_بيند_فونك": "pywayland.protocol_core.globals.global_bind_func",
    "بيويلاند_بروتوكول_كور_جلوبالس_جلوبال_ديستروي": "pywayland.protocol_core.globals.Global.destroy",
    "بيويلاند_بروتوكول_كور_ريساورك_ريساورك": "pywayland.protocol_core.resource.Resource",
    "بيويلاند_بروتوكول_كور_ريساورك_ريساورك_أضف_ديستروي_ليستينير": "pywayland.protocol_core.resource.Resource.add_destroy_listener",
    "بيويلاند_بروتوكول_كور_ريساورك_ريساورك_جلب_يد": "pywayland.protocol_core.resource.Resource.get_id",
    "بيويلاند_بروتوكول_كور_ريساورك_ريساورك_ديستروي": "pywayland.protocol_core.resource.Resource.destroy",
    "بيويلاند_بروتوكول_كور_ميساج_ميساج": "pywayland.protocol_core.message.Message",
    "بيويلاند_بروتوكول_كور_ميساج_ميساج_ارجومينتس_إلى_ك": "pywayland.protocol_core.message.Message.arguments_to_c",
    "بيويلاند_بروتوكول_كور_ميساج_ميساج_بويلد_ميساج_ستروكت": "pywayland.protocol_core.message.Message.build_message_struct",
    "بيويلاند_بروتوكول_كور_ميساج_ميساج_ك_إلى_ارجومينتس": "pywayland.protocol_core.message.Message.c_to_arguments",
    "بيويلاند_بروتوكول_كور_ينتيرفاك_ينتيرفاك": "pywayland.protocol_core.interface.Interface",
    "بيويلاند_بروتوكول_كور_ينتيرفاك_ينتيرفاك_ريكويست": "pywayland.protocol_core.interface.Interface.request",
    "بيويلاند_بروتوكول_كور_ينتيرفاك_ينتيرفاك_ميتا": "pywayland.protocol_core.interface.InterfaceMeta",
    "بيويلاند_بروتوكول_كور_ينتيرفاك_ينتيرفاك_يفينت": "pywayland.protocol_core.interface.Interface.event",
    "بيويلاند_ديسباتشير_ديسباتشير": "pywayland.dispatcher.Dispatcher",
    "بيويلاند_ديسباتشير_ديسباتشير_فونك": "pywayland.dispatcher.dispatcher_func",
    "بيويلاند_ديسباتشير_ريساورك_ديستروي_فونك": "pywayland.dispatcher.resource_destroy_func",
    "بيويلاند_سكانير_ارجومينت_ارجومينت": "pywayland.scanner.argument.Argument",
    "بيويلاند_سكانير_ارجومينت_ارجومينت_اوتبوت_دوك_بارام": "pywayland.scanner.argument.Argument.output_doc_param",
    "بيويلاند_سكانير_ارجومينت_ارجومينت_اوتبوت_دوك_ريت": "pywayland.scanner.argument.Argument.output_doc_ret",
    "بيويلاند_سكانير_ارجومينت_ارجومينت_بارس": "pywayland.scanner.argument.Argument.parse",
    "بيويلاند_سكانير_ارجومينت_ارجومينت_نوع": "pywayland.scanner.argument.ArgumentType",
    "بيويلاند_سكانير_بروتوكول_بروتوكول": "pywayland.scanner.protocol.Protocol",
    "بيويلاند_سكانير_بروتوكول_بروتوكول_اوتبوت": "pywayland.scanner.protocol.Protocol.output",
    "بيويلاند_سكانير_بروتوكول_بروتوكول_بارس": "pywayland.scanner.protocol.Protocol.parse",
    "بيويلاند_سكانير_بروتوكول_بروتوكول_بارس_ملف": "pywayland.scanner.protocol.Protocol.parse_file",
    "بيويلاند_سكانير_برينتير_برينتير": "pywayland.scanner.printer.Printer",
    "بيويلاند_سكانير_برينتير_برينتير_اكتب": "pywayland.scanner.printer.Printer.write",
    "بيويلاند_سكانير_برينتير_برينتير_امسح": "pywayland.scanner.printer.Printer.clear",
    "بيويلاند_سكانير_برينتير_برينتير_دوك": "pywayland.scanner.printer.Printer.doc",
    "بيويلاند_سكانير_برينتير_برينتير_دوكسترينج": "pywayland.scanner.printer.Printer.docstring",
    "بيويلاند_سكانير_برينتير_برينتير_يندينتيد": "pywayland.scanner.printer.Printer.indented",
    "بيويلاند_سكانير_ديسكريبتيون_ديسكريبتيون": "pywayland.scanner.description.Description",
    "بيويلاند_سكانير_ديسكريبتيون_ديسكريبتيون_اوتبوت": "pywayland.scanner.description.Description.output",
    "بيويلاند_سكانير_ديسكريبتيون_ديسكريبتيون_بارس": "pywayland.scanner.description.Description.parse",
    "بيويلاند_سكانير_ريكويست_ريكويست": "pywayland.scanner.request.Request",
    "بيويلاند_سكانير_ريكويست_ريكويست_اوتبوت_بودي": "pywayland.scanner.request.Request.output_body",
    "بيويلاند_سكانير_ريكويست_ريكويست_اوتبوت_دوك_بارامس": "pywayland.scanner.request.Request.output_doc_params",
    "بيويلاند_سكانير_ريكويست_ريكويست_اوتبوت_دوك_ريت": "pywayland.scanner.request.Request.output_doc_ret",
    "بيويلاند_سكانير_ريكويست_ريكويست_بارس": "pywayland.scanner.request.Request.parse",
    "بيويلاند_سكانير_كوبيريغت_كوبيريغت": "pywayland.scanner.copyright.Copyright",
    "بيويلاند_سكانير_كوبيريغت_كوبيريغت_اوتبوت": "pywayland.scanner.copyright.Copyright.output",
    "بيويلاند_سكانير_كوبيريغت_كوبيريغت_بارس": "pywayland.scanner.copyright.Copyright.parse",
    "بيويلاند_سكانير_ميثود_ميثود": "pywayland.scanner.method.Method",
    "بيويلاند_سكانير_ميثود_ميثود_اوتبوت": "pywayland.scanner.method.Method.output",
    "بيويلاند_سكانير_ميثود_ميثود_اوتبوت_بودي": "pywayland.scanner.method.Method.output_body",
    "بيويلاند_سكانير_ميثود_ميثود_اوتبوت_دوك": "pywayland.scanner.method.Method.output_doc",
    "بيويلاند_سكانير_ميثود_ميثود_اوتبوت_دوك_بارامس": "pywayland.scanner.method.Method.output_doc_params",
    "بيويلاند_سكانير_ميثود_ميثود_يمبورتس": "pywayland.scanner.method.Method.imports",
    "بيويلاند_سكانير_يفينت_يفينت": "pywayland.scanner.event.Event",
    "بيويلاند_سكانير_يفينت_يفينت_اوتبوت_بودي": "pywayland.scanner.event.Event.output_body",
    "بيويلاند_سكانير_يفينت_يفينت_اوتبوت_دوك_بارامس": "pywayland.scanner.event.Event.output_doc_params",
    "بيويلاند_سكانير_يفينت_يفينت_بارس": "pywayland.scanner.event.Event.parse",
    "بيويلاند_سكانير_يليمينت_يليمينت": "pywayland.scanner.element.Element",
    "بيويلاند_سكانير_يليمينت_يليمينت_بارس": "pywayland.scanner.element.Element.parse",
    "بيويلاند_سكانير_يليمينت_يليمينت_بارس_اتريبوت": "pywayland.scanner.element.Element.parse_attribute",
    "بيويلاند_سكانير_يليمينت_يليمينت_بارس_بكداتا": "pywayland.scanner.element.Element.parse_pcdata",
    "بيويلاند_سكانير_يليمينت_يليمينت_بارس_تشيلد": "pywayland.scanner.element.Element.parse_child",
    "بيويلاند_سكانير_يليمينت_يليمينت_بارس_ريبيتيد_تشيلد": "pywayland.scanner.element.Element.parse_repeated_child",
    "بيويلاند_سكانير_يليمينت_يليمينت_بارس_وبتيونال_اتريبوت": "pywayland.scanner.element.Element.parse_optional_attribute",
    "بيويلاند_سكانير_يليمينت_يليمينت_بارس_وبتيونال_تشيلد": "pywayland.scanner.element.Element.parse_optional_child",
    "بيويلاند_سكانير_ينتري_ينتري": "pywayland.scanner.entry.Entry",
    "بيويلاند_سكانير_ينتري_ينتري_اوتبوت": "pywayland.scanner.entry.Entry.output",
    "بيويلاند_سكانير_ينتري_ينتري_بارس": "pywayland.scanner.entry.Entry.parse",
    "بيويلاند_سكانير_ينتيرفاك_ينتيرفاك": "pywayland.scanner.interface.Interface",
    "بيويلاند_سكانير_ينتيرفاك_ينتيرفاك_اوتبوت_اتريبوتيس": "pywayland.scanner.interface.Interface.output_attributes",
    "بيويلاند_سكانير_ينتيرفاك_ينتيرفاك_اوتبوت_جلوبال": "pywayland.scanner.interface.Interface.output_global",
    "بيويلاند_سكانير_ينتيرفاك_ينتيرفاك_اوتبوت_ريكويستس": "pywayland.scanner.interface.Interface.output_requests",
    "بيويلاند_سكانير_ينتيرفاك_ينتيرفاك_اوتبوت_يفينتس": "pywayland.scanner.interface.Interface.output_events",
    "بيويلاند_سكانير_ينتيرفاك_ينتيرفاك_اوتبوت_ينتيرفاك": "pywayland.scanner.interface.Interface.output_interface",
    "بيويلاند_سكانير_ينتيرفاك_ينتيرفاك_بارس": "pywayland.scanner.interface.Interface.parse",
    "بيويلاند_سكانير_ينتيرفاك_ينتيرفاك_جلب_يمبورتس": "pywayland.scanner.interface.Interface.get_imports",
    "بيويلاند_سكانير_ينوم_ينوم": "pywayland.scanner.enum.Enum",
    "بيويلاند_سكانير_ينوم_ينوم_اوتبوت": "pywayland.scanner.enum.Enum.output",
    "بيويلاند_سكانير_ينوم_ينوم_بارس": "pywayland.scanner.enum.Enum.parse",
    "بيويلاند_سيرفير_ديسبلي_ديسبلي": "pywayland.server.display.Display",
    "بيويلاند_سيرفير_ديسبلي_ديسبلي_أضف_سوكيت": "pywayland.server.display.Display.add_socket",
    "بيويلاند_سيرفير_ديسبلي_ديسبلي_أضف_شم_فورمات": "pywayland.server.display.Display.add_shm_format",
    "بيويلاند_سيرفير_ديسبلي_ديسبلي_التالي_سيريال": "pywayland.server.display.Display.next_serial",
    "بيويلاند_سيرفير_ديسبلي_ديسبلي_تيرمينات": "pywayland.server.display.Display.terminate",
    "بيويلاند_سيرفير_ديسبلي_ديسبلي_جلب_سيريال": "pywayland.server.display.Display.get_serial",
    "بيويلاند_سيرفير_ديسبلي_ديسبلي_جلب_يفينت_لوب": "pywayland.server.display.Display.get_event_loop",
    "بيويلاند_سيرفير_ديسبلي_ديسبلي_ديستروي": "pywayland.server.display.Display.destroy",
    "بيويلاند_سيرفير_ديسبلي_ديسبلي_شغّل": "pywayland.server.display.Display.run",
    "بيويلاند_سيرفير_ديسبلي_ديسبلي_فلوش_كلينتس": "pywayland.server.display.Display.flush_clients",
    "بيويلاند_سيرفير_ديسبلي_ديسبلي_ينيت_شم": "pywayland.server.display.Display.init_shm",
    "بيويلاند_سيرفير_كلينت_كلينت": "pywayland.server.client.Client",
    "بيويلاند_سيرفير_كلينت_كلينت_أضف_ديستروي_ليستينير": "pywayland.server.client.Client.add_destroy_listener",
    "بيويلاند_سيرفير_كلينت_كلينت_جلب_كريدينتيالس": "pywayland.server.client.Client.get_credentials",
    "بيويلاند_سيرفير_كلينت_كلينت_جلب_وبجيكت": "pywayland.server.client.Client.get_object",
    "بيويلاند_سيرفير_كلينت_كلينت_ديستروي": "pywayland.server.client.Client.destroy",
    "بيويلاند_سيرفير_كلينت_كلينت_فروم_ريساورك": "pywayland.server.client.Client.from_resource",
    "بيويلاند_سيرفير_كلينت_كلينت_فلوش": "pywayland.server.client.Client.flush",
    "بيويلاند_سيرفير_ليستينير_سيجنال": "pywayland.server.listener.Signal",
    "بيويلاند_سيرفير_ليستينير_سيجنال_أضف": "pywayland.server.listener.Signal.add",
    "بيويلاند_سيرفير_ليستينير_سيجنال_احذف_ليستينيرس": "pywayland.server.listener.Signal.remove_listeners",
    "بيويلاند_سيرفير_ليستينير_سيجنال_يميت": "pywayland.server.listener.Signal.emit",
    "بيويلاند_سيرفير_ليستينير_ليستينير": "pywayland.server.listener.Listener",
    "بيويلاند_سيرفير_ليستينير_ليستينير_احذف": "pywayland.server.listener.Listener.remove",
    "بيويلاند_سيرفير_ليستينير_نوتيفي_فونك": "pywayland.server.listener.notify_func",
    "بيويلاند_سيرفير_يفينتلوب_رد_نداء_معلومات": "pywayland.server.eventloop.CallbackInfo",
    "بيويلاند_سيرفير_يفينتلوب_يفينت_ساورك": "pywayland.server.eventloop.EventSource",
    "بيويلاند_سيرفير_يفينتلوب_يفينت_ساورك_احذف": "pywayland.server.eventloop.EventSource.remove",
    "بيويلاند_سيرفير_يفينتلوب_يفينت_ساورك_تشيك": "pywayland.server.eventloop.EventSource.check",
    "بيويلاند_سيرفير_يفينتلوب_يفينت_ساورك_تيمير_حدّث": "pywayland.server.eventloop.EventSource.timer_update",
    "بيويلاند_سيرفير_يفينتلوب_يفينت_لوب": "pywayland.server.eventloop.EventLoop",
    "بيويلاند_سيرفير_يفينتلوب_يفينت_لوب_أضف_تيمير": "pywayland.server.eventloop.EventLoop.add_timer",
    "بيويلاند_سيرفير_يفينتلوب_يفينت_لوب_أضف_ديستروي_ليستينير": "pywayland.server.eventloop.EventLoop.add_destroy_listener",
    "بيويلاند_سيرفير_يفينتلوب_يفينت_لوب_أضف_سيجنال": "pywayland.server.eventloop.EventLoop.add_signal",
    "بيويلاند_سيرفير_يفينتلوب_يفينت_لوب_أضف_فد": "pywayland.server.eventloop.EventLoop.add_fd",
    "بيويلاند_سيرفير_يفينتلوب_يفينت_لوب_أضف_يدل": "pywayland.server.eventloop.EventLoop.add_idle",
    "بيويلاند_سيرفير_يفينتلوب_يفينت_لوب_تيمير_فونك": "pywayland.server.eventloop.event_loop_timer_func",
    "بيويلاند_سيرفير_يفينتلوب_يفينت_لوب_ديسباتش": "pywayland.server.eventloop.EventLoop.dispatch",
    "بيويلاند_سيرفير_يفينتلوب_يفينت_لوب_ديسباتش_يدل": "pywayland.server.eventloop.EventLoop.dispatch_idle",
    "بيويلاند_سيرفير_يفينتلوب_يفينت_لوب_ديستروي": "pywayland.server.eventloop.EventLoop.destroy",
    "بيويلاند_سيرفير_يفينتلوب_يفينت_لوب_سيجنال_فونك": "pywayland.server.eventloop.event_loop_signal_func",
    "بيويلاند_سيرفير_يفينتلوب_يفينت_لوب_فد_فونك": "pywayland.server.eventloop.event_loop_fd_func",
    "بيويلاند_سيرفير_يفينتلوب_يفينت_لوب_يدل_فونك": "pywayland.server.eventloop.event_loop_idle_func",
    "بيويلاند_في_بويلد_في_كومبيل": "pywayland.ffi_build.ffi_compile",
    "بيويلاند_كلينت_ديسبلي_ديسبلي": "pywayland.client.display.Display",
    "بيويلاند_كلينت_ديسبلي_ديسبلي_اقرأ": "pywayland.client.display.Display.read",
    "بيويلاند_كلينت_ديسبلي_ديسبلي_جلب_فد": "pywayland.client.display.Display.get_fd",
    "بيويلاند_كلينت_ديسبلي_ديسبلي_ديسباتش": "pywayland.client.display.Display.dispatch",
    "بيويلاند_كلينت_ديسبلي_ديسبلي_ديسكونيكت": "pywayland.client.display.Display.disconnect",
    "بيويلاند_كلينت_ديسبلي_ديسبلي_راوندتريب": "pywayland.client.display.Display.roundtrip",
    "بيويلاند_كلينت_ديسبلي_ديسبلي_فلوش": "pywayland.client.display.Display.flush",
    "بيويلاند_كلينت_ديسبلي_ديسبلي_كونيكت": "pywayland.client.display.Display.connect",
    "بيويلاند_كلينت_يفينتكويوي_يفينت_كويوي": "pywayland.client.eventqueue.EventQueue",
    "بيويلاند_كلينت_يفينتكويوي_يفينت_كويوي_ديستروي": "pywayland.client.eventqueue.EventQueue.destroy",
    "بيويلاند_وتيلس_انونيماوس_ملف": "pywayland.utils.AnonymousFile",
    "بيويلاند_وتيلس_انونيماوس_ملف_أغلق": "pywayland.utils.AnonymousFile.close",
    "بيويلاند_وتيلس_انونيماوس_ملف_افتح": "pywayland.utils.AnonymousFile.open",
    "بيويلاند_وتيلس_ول_قائمة_فور_يتش": "pywayland.utils.wl_list_for_each",
    "بيويلاند_وتيلس_ول_كونتينير_من": "pywayland.utils.wl_container_of",
    "بيويلاند_وتيلس_ينسور_فاليد": "pywayland.utils.ensure_valid",
}

PYWAYLAND_CONSTS = {
    "بيويلاند_بروتوكول_كور_ارجومينت_TYPE_تشيكينج": "pywayland.protocol_core.argument.TYPE_CHECKING",
    "بيويلاند_بروتوكول_كور_بروكسي_TYPE_تشيكينج": "pywayland.protocol_core.proxy.TYPE_CHECKING",
    "بيويلاند_بروتوكول_كور_جلوبالس_TYPE_تشيكينج": "pywayland.protocol_core.globals.TYPE_CHECKING",
    "بيويلاند_بروتوكول_كور_ريساورك_TYPE_تشيكينج": "pywayland.protocol_core.resource.TYPE_CHECKING",
    "بيويلاند_بروتوكول_كور_ميساج_TYPE_تشيكينج": "pywayland.protocol_core.message.TYPE_CHECKING",
    "بيويلاند_بروتوكول_كور_ينتيرفاك_TYPE_تشيكينج": "pywayland.protocol_core.interface.TYPE_CHECKING",
    "بيويلاند_ديسباتشير_TYPE_تشيكينج": "pywayland.dispatcher.TYPE_CHECKING",
    "بيويلاند_سكانير_ارجومينت_NO_IFACE_NAME": "pywayland.scanner.argument.NO_IFACE_NAME",
    "بيويلاند_سكانير_برينتير_BASE_PATH": "pywayland.scanner.printer.BASE_PATH",
    "بيويلاند_سكانير_برينتير_DOC_WIDTH": "pywayland.scanner.printer.DOC_WIDTH",
    "بيويلاند_سكانير_برينتير_HEAD_MSG": "pywayland.scanner.printer.HEAD_MSG",
    "بيويلاند_سكانير_برينتير_RE_DOC": "pywayland.scanner.printer.RE_DOC",
    "بيويلاند_سكانير_برينتير_TAB_STOP": "pywayland.scanner.printer.TAB_STOP",
    "بيويلاند_سكانير_ريكويست_NO_IFACE": "pywayland.scanner.request.NO_IFACE",
    "بيويلاند_سكانير_ريكويست_NO_IFACE_فيرسيون": "pywayland.scanner.request.NO_IFACE_VERSION",
    "بيويلاند_سيرفير_ديسبلي_TYPE_تشيكينج": "pywayland.server.display.TYPE_CHECKING",
    "بيويلاند_سيرفير_كلينت_TYPE_تشيكينج": "pywayland.server.client.TYPE_CHECKING",
    "بيويلاند_سيرفير_ليستينير_TYPE_تشيكينج": "pywayland.server.listener.TYPE_CHECKING",
    "بيويلاند_سيرفير_يفينتلوب_TYPE_تشيكينج": "pywayland.server.eventloop.TYPE_CHECKING",
    "بيويلاند_في_بويلد_CDEF": "pywayland.ffi_build.CDEF",
    "بيويلاند_في_بويلد_ساورك": "pywayland.ffi_build.SOURCE",
    "بيويلاند_كلينت_ديسبلي_TYPE_تشيكينج": "pywayland.client.display.TYPE_CHECKING",
    "بيويلاند_كلينت_يفينتكويوي_TYPE_تشيكينج": "pywayland.client.eventqueue.TYPE_CHECKING",
    "بيويلاند_وتيلس_TYPE_تشيكينج": "pywayland.utils.TYPE_CHECKING",
}

IMPORT_MODULES = ['pywayland', 'pywayland.client.display', 'pywayland.client.eventqueue', 'pywayland.dispatcher', 'pywayland.ffi_build', 'pywayland.protocol_core.argument', 'pywayland.protocol_core.globals', 'pywayland.protocol_core.interface', 'pywayland.protocol_core.message', 'pywayland.protocol_core.proxy', 'pywayland.protocol_core.resource', 'pywayland.scanner.argument', 'pywayland.scanner.copyright', 'pywayland.scanner.description', 'pywayland.scanner.element', 'pywayland.scanner.entry', 'pywayland.scanner.enum', 'pywayland.scanner.event', 'pywayland.scanner.interface', 'pywayland.scanner.method', 'pywayland.scanner.printer', 'pywayland.scanner.protocol', 'pywayland.scanner.request', 'pywayland.server.client', 'pywayland.server.display', 'pywayland.server.eventloop', 'pywayland.server.listener', 'pywayland.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pywayland)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYWAYLAND_HELP = [
    "# pywayland - مكتبة pywayland للغة APL",
]

_PYWAYLAND_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pywayland_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYWAYLAND_CONSTS:
        return PYWAYLAND_CONSTS[word]
    if word in PYWAYLAND_FUNCS:
        return PYWAYLAND_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYWAYLAND_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYWAYLAND_TOKEN.sub(_pywayland_replace, text)
