Last updated: 2026-12-14

# مكتبة pywayland للغة APL

مكتبة pywayland للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pywayland`.

## التثبيت

```
عمار مكتبة تحميل pywayland
```

أو من داخل مشروعك:

```apl
استورد pywayland
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pywayland`، فلازم تكون متسطبة:

```
pip install pywayland
```

## الكلمات اللي بتضيفها

**163 عنصراً عربياً** (الدوال: 139، الثوابت: 24).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيويلاند_بروتوكول_كور_ارجومينت_ارجومينت` | `pywayland.protocol_core.argument.Argument` | دالة |
| `بيويلاند_بروتوكول_كور_بروكسي_بروكسي` | `pywayland.protocol_core.proxy.Proxy` | دالة |
| `بيويلاند_بروتوكول_كور_بروكسي_بروكسي_ديستروي` | `pywayland.protocol_core.proxy.Proxy.destroy` | دالة |
| `بيويلاند_بروتوكول_كور_جلوبالس_جلوبال` | `pywayland.protocol_core.globals.Global` | دالة |
| `بيويلاند_بروتوكول_كور_جلوبالس_جلوبال_بيند_فونك` | `pywayland.protocol_core.globals.global_bind_func` | دالة |
| `بيويلاند_بروتوكول_كور_جلوبالس_جلوبال_ديستروي` | `pywayland.protocol_core.globals.Global.destroy` | دالة |
| `بيويلاند_بروتوكول_كور_ريساورك_ريساورك` | `pywayland.protocol_core.resource.Resource` | دالة |
| `بيويلاند_بروتوكول_كور_ريساورك_ريساورك_أضف_ديستروي_ليستينير` | `pywayland.protocol_core.resource.Resource.add_destroy_listener` | دالة |
| `بيويلاند_بروتوكول_كور_ريساورك_ريساورك_جلب_يد` | `pywayland.protocol_core.resource.Resource.get_id` | دالة |
| `بيويلاند_بروتوكول_كور_ريساورك_ريساورك_ديستروي` | `pywayland.protocol_core.resource.Resource.destroy` | دالة |
| `بيويلاند_بروتوكول_كور_ميساج_ميساج` | `pywayland.protocol_core.message.Message` | دالة |
| `بيويلاند_بروتوكول_كور_ميساج_ميساج_ارجومينتس_إلى_ك` | `pywayland.protocol_core.message.Message.arguments_to_c` | دالة |
| `بيويلاند_بروتوكول_كور_ميساج_ميساج_بويلد_ميساج_ستروكت` | `pywayland.protocol_core.message.Message.build_message_struct` | دالة |
| `بيويلاند_بروتوكول_كور_ميساج_ميساج_ك_إلى_ارجومينتس` | `pywayland.protocol_core.message.Message.c_to_arguments` | دالة |
| `بيويلاند_بروتوكول_كور_ينتيرفاك_ينتيرفاك` | `pywayland.protocol_core.interface.Interface` | دالة |
| `بيويلاند_بروتوكول_كور_ينتيرفاك_ينتيرفاك_ريكويست` | `pywayland.protocol_core.interface.Interface.request` | دالة |
| `بيويلاند_بروتوكول_كور_ينتيرفاك_ينتيرفاك_ميتا` | `pywayland.protocol_core.interface.InterfaceMeta` | دالة |
| `بيويلاند_بروتوكول_كور_ينتيرفاك_ينتيرفاك_يفينت` | `pywayland.protocol_core.interface.Interface.event` | دالة |
| `بيويلاند_ديسباتشير_ديسباتشير` | `pywayland.dispatcher.Dispatcher` | دالة |
| `بيويلاند_ديسباتشير_ديسباتشير_فونك` | `pywayland.dispatcher.dispatcher_func` | دالة |
| `بيويلاند_ديسباتشير_ريساورك_ديستروي_فونك` | `pywayland.dispatcher.resource_destroy_func` | دالة |
| `بيويلاند_سكانير_ارجومينت_ارجومينت` | `pywayland.scanner.argument.Argument` | دالة |
| `بيويلاند_سكانير_ارجومينت_ارجومينت_اوتبوت_دوك_بارام` | `pywayland.scanner.argument.Argument.output_doc_param` | دالة |
| `بيويلاند_سكانير_ارجومينت_ارجومينت_اوتبوت_دوك_ريت` | `pywayland.scanner.argument.Argument.output_doc_ret` | دالة |
| `بيويلاند_سكانير_ارجومينت_ارجومينت_بارس` | `pywayland.scanner.argument.Argument.parse` | دالة |
| `بيويلاند_سكانير_ارجومينت_ارجومينت_نوع` | `pywayland.scanner.argument.ArgumentType` | دالة |
| `بيويلاند_سكانير_بروتوكول_بروتوكول` | `pywayland.scanner.protocol.Protocol` | دالة |
| `بيويلاند_سكانير_بروتوكول_بروتوكول_اوتبوت` | `pywayland.scanner.protocol.Protocol.output` | دالة |
| `بيويلاند_سكانير_بروتوكول_بروتوكول_بارس` | `pywayland.scanner.protocol.Protocol.parse` | دالة |
| `بيويلاند_سكانير_بروتوكول_بروتوكول_بارس_ملف` | `pywayland.scanner.protocol.Protocol.parse_file` | دالة |
| `بيويلاند_سكانير_برينتير_برينتير` | `pywayland.scanner.printer.Printer` | دالة |
| `بيويلاند_سكانير_برينتير_برينتير_اكتب` | `pywayland.scanner.printer.Printer.write` | دالة |
| `بيويلاند_سكانير_برينتير_برينتير_امسح` | `pywayland.scanner.printer.Printer.clear` | دالة |
| `بيويلاند_سكانير_برينتير_برينتير_دوك` | `pywayland.scanner.printer.Printer.doc` | دالة |
| `بيويلاند_سكانير_برينتير_برينتير_دوكسترينج` | `pywayland.scanner.printer.Printer.docstring` | دالة |
| `بيويلاند_سكانير_برينتير_برينتير_يندينتيد` | `pywayland.scanner.printer.Printer.indented` | دالة |
| `بيويلاند_سكانير_ديسكريبتيون_ديسكريبتيون` | `pywayland.scanner.description.Description` | دالة |
| `بيويلاند_سكانير_ديسكريبتيون_ديسكريبتيون_اوتبوت` | `pywayland.scanner.description.Description.output` | دالة |
| `بيويلاند_سكانير_ديسكريبتيون_ديسكريبتيون_بارس` | `pywayland.scanner.description.Description.parse` | دالة |
| `بيويلاند_سكانير_ريكويست_ريكويست` | `pywayland.scanner.request.Request` | دالة |
| `بيويلاند_سكانير_ريكويست_ريكويست_اوتبوت_بودي` | `pywayland.scanner.request.Request.output_body` | دالة |
| `بيويلاند_سكانير_ريكويست_ريكويست_اوتبوت_دوك_بارامس` | `pywayland.scanner.request.Request.output_doc_params` | دالة |
| `بيويلاند_سكانير_ريكويست_ريكويست_اوتبوت_دوك_ريت` | `pywayland.scanner.request.Request.output_doc_ret` | دالة |
| `بيويلاند_سكانير_ريكويست_ريكويست_بارس` | `pywayland.scanner.request.Request.parse` | دالة |
| `بيويلاند_سكانير_كوبيريغت_كوبيريغت` | `pywayland.scanner.copyright.Copyright` | دالة |
| `بيويلاند_سكانير_كوبيريغت_كوبيريغت_اوتبوت` | `pywayland.scanner.copyright.Copyright.output` | دالة |
| `بيويلاند_سكانير_كوبيريغت_كوبيريغت_بارس` | `pywayland.scanner.copyright.Copyright.parse` | دالة |
| `بيويلاند_سكانير_ميثود_ميثود` | `pywayland.scanner.method.Method` | دالة |
| `بيويلاند_سكانير_ميثود_ميثود_اوتبوت` | `pywayland.scanner.method.Method.output` | دالة |
| `بيويلاند_سكانير_ميثود_ميثود_اوتبوت_بودي` | `pywayland.scanner.method.Method.output_body` | دالة |
| `بيويلاند_سكانير_ميثود_ميثود_اوتبوت_دوك` | `pywayland.scanner.method.Method.output_doc` | دالة |
| `بيويلاند_سكانير_ميثود_ميثود_اوتبوت_دوك_بارامس` | `pywayland.scanner.method.Method.output_doc_params` | دالة |
| `بيويلاند_سكانير_ميثود_ميثود_يمبورتس` | `pywayland.scanner.method.Method.imports` | دالة |
| `بيويلاند_سكانير_يفينت_يفينت` | `pywayland.scanner.event.Event` | دالة |
| `بيويلاند_سكانير_يفينت_يفينت_اوتبوت_بودي` | `pywayland.scanner.event.Event.output_body` | دالة |
| `بيويلاند_سكانير_يفينت_يفينت_اوتبوت_دوك_بارامس` | `pywayland.scanner.event.Event.output_doc_params` | دالة |
| `بيويلاند_سكانير_يفينت_يفينت_بارس` | `pywayland.scanner.event.Event.parse` | دالة |
| `بيويلاند_سكانير_يليمينت_يليمينت` | `pywayland.scanner.element.Element` | دالة |
| `بيويلاند_سكانير_يليمينت_يليمينت_بارس` | `pywayland.scanner.element.Element.parse` | دالة |
| `بيويلاند_سكانير_يليمينت_يليمينت_بارس_اتريبوت` | `pywayland.scanner.element.Element.parse_attribute` | دالة |
| `بيويلاند_سكانير_يليمينت_يليمينت_بارس_بكداتا` | `pywayland.scanner.element.Element.parse_pcdata` | دالة |
| `بيويلاند_سكانير_يليمينت_يليمينت_بارس_تشيلد` | `pywayland.scanner.element.Element.parse_child` | دالة |
| `بيويلاند_سكانير_يليمينت_يليمينت_بارس_ريبيتيد_تشيلد` | `pywayland.scanner.element.Element.parse_repeated_child` | دالة |
| `بيويلاند_سكانير_يليمينت_يليمينت_بارس_وبتيونال_اتريبوت` | `pywayland.scanner.element.Element.parse_optional_attribute` | دالة |
| `بيويلاند_سكانير_يليمينت_يليمينت_بارس_وبتيونال_تشيلد` | `pywayland.scanner.element.Element.parse_optional_child` | دالة |
| `بيويلاند_سكانير_ينتري_ينتري` | `pywayland.scanner.entry.Entry` | دالة |
| `بيويلاند_سكانير_ينتري_ينتري_اوتبوت` | `pywayland.scanner.entry.Entry.output` | دالة |
| `بيويلاند_سكانير_ينتري_ينتري_بارس` | `pywayland.scanner.entry.Entry.parse` | دالة |
| `بيويلاند_سكانير_ينتيرفاك_ينتيرفاك` | `pywayland.scanner.interface.Interface` | دالة |
| `بيويلاند_سكانير_ينتيرفاك_ينتيرفاك_اوتبوت_اتريبوتيس` | `pywayland.scanner.interface.Interface.output_attributes` | دالة |
| `بيويلاند_سكانير_ينتيرفاك_ينتيرفاك_اوتبوت_جلوبال` | `pywayland.scanner.interface.Interface.output_global` | دالة |
| `بيويلاند_سكانير_ينتيرفاك_ينتيرفاك_اوتبوت_ريكويستس` | `pywayland.scanner.interface.Interface.output_requests` | دالة |
| `بيويلاند_سكانير_ينتيرفاك_ينتيرفاك_اوتبوت_يفينتس` | `pywayland.scanner.interface.Interface.output_events` | دالة |
| `بيويلاند_سكانير_ينتيرفاك_ينتيرفاك_اوتبوت_ينتيرفاك` | `pywayland.scanner.interface.Interface.output_interface` | دالة |
| `بيويلاند_سكانير_ينتيرفاك_ينتيرفاك_بارس` | `pywayland.scanner.interface.Interface.parse` | دالة |
| `بيويلاند_سكانير_ينتيرفاك_ينتيرفاك_جلب_يمبورتس` | `pywayland.scanner.interface.Interface.get_imports` | دالة |
| `بيويلاند_سكانير_ينوم_ينوم` | `pywayland.scanner.enum.Enum` | دالة |
| `بيويلاند_سكانير_ينوم_ينوم_اوتبوت` | `pywayland.scanner.enum.Enum.output` | دالة |
| `بيويلاند_سكانير_ينوم_ينوم_بارس` | `pywayland.scanner.enum.Enum.parse` | دالة |
| `بيويلاند_سيرفير_ديسبلي_ديسبلي` | `pywayland.server.display.Display` | دالة |
| `بيويلاند_سيرفير_ديسبلي_ديسبلي_أضف_سوكيت` | `pywayland.server.display.Display.add_socket` | دالة |
| `بيويلاند_سيرفير_ديسبلي_ديسبلي_أضف_شم_فورمات` | `pywayland.server.display.Display.add_shm_format` | دالة |
| `بيويلاند_سيرفير_ديسبلي_ديسبلي_التالي_سيريال` | `pywayland.server.display.Display.next_serial` | دالة |
| `بيويلاند_سيرفير_ديسبلي_ديسبلي_تيرمينات` | `pywayland.server.display.Display.terminate` | دالة |
| `بيويلاند_سيرفير_ديسبلي_ديسبلي_جلب_سيريال` | `pywayland.server.display.Display.get_serial` | دالة |
| `بيويلاند_سيرفير_ديسبلي_ديسبلي_جلب_يفينت_لوب` | `pywayland.server.display.Display.get_event_loop` | دالة |
| `بيويلاند_سيرفير_ديسبلي_ديسبلي_ديستروي` | `pywayland.server.display.Display.destroy` | دالة |
| `بيويلاند_سيرفير_ديسبلي_ديسبلي_شغّل` | `pywayland.server.display.Display.run` | دالة |
| `بيويلاند_سيرفير_ديسبلي_ديسبلي_فلوش_كلينتس` | `pywayland.server.display.Display.flush_clients` | دالة |
| `بيويلاند_سيرفير_ديسبلي_ديسبلي_ينيت_شم` | `pywayland.server.display.Display.init_shm` | دالة |
| `بيويلاند_سيرفير_كلينت_كلينت` | `pywayland.server.client.Client` | دالة |
| `بيويلاند_سيرفير_كلينت_كلينت_أضف_ديستروي_ليستينير` | `pywayland.server.client.Client.add_destroy_listener` | دالة |
| `بيويلاند_سيرفير_كلينت_كلينت_جلب_كريدينتيالس` | `pywayland.server.client.Client.get_credentials` | دالة |
| `بيويلاند_سيرفير_كلينت_كلينت_جلب_وبجيكت` | `pywayland.server.client.Client.get_object` | دالة |
| `بيويلاند_سيرفير_كلينت_كلينت_ديستروي` | `pywayland.server.client.Client.destroy` | دالة |
| `بيويلاند_سيرفير_كلينت_كلينت_فروم_ريساورك` | `pywayland.server.client.Client.from_resource` | دالة |
| `بيويلاند_سيرفير_كلينت_كلينت_فلوش` | `pywayland.server.client.Client.flush` | دالة |
| `بيويلاند_سيرفير_ليستينير_سيجنال` | `pywayland.server.listener.Signal` | دالة |
| `بيويلاند_سيرفير_ليستينير_سيجنال_أضف` | `pywayland.server.listener.Signal.add` | دالة |
| `بيويلاند_سيرفير_ليستينير_سيجنال_احذف_ليستينيرس` | `pywayland.server.listener.Signal.remove_listeners` | دالة |
| `بيويلاند_سيرفير_ليستينير_سيجنال_يميت` | `pywayland.server.listener.Signal.emit` | دالة |
| `بيويلاند_سيرفير_ليستينير_ليستينير` | `pywayland.server.listener.Listener` | دالة |
| `بيويلاند_سيرفير_ليستينير_ليستينير_احذف` | `pywayland.server.listener.Listener.remove` | دالة |
| `بيويلاند_سيرفير_ليستينير_نوتيفي_فونك` | `pywayland.server.listener.notify_func` | دالة |
| `بيويلاند_سيرفير_يفينتلوب_رد_نداء_معلومات` | `pywayland.server.eventloop.CallbackInfo` | دالة |
| `بيويلاند_سيرفير_يفينتلوب_يفينت_ساورك` | `pywayland.server.eventloop.EventSource` | دالة |
| `بيويلاند_سيرفير_يفينتلوب_يفينت_ساورك_احذف` | `pywayland.server.eventloop.EventSource.remove` | دالة |
| `بيويلاند_سيرفير_يفينتلوب_يفينت_ساورك_تشيك` | `pywayland.server.eventloop.EventSource.check` | دالة |
| `بيويلاند_سيرفير_يفينتلوب_يفينت_ساورك_تيمير_حدّث` | `pywayland.server.eventloop.EventSource.timer_update` | دالة |
| `بيويلاند_سيرفير_يفينتلوب_يفينت_لوب` | `pywayland.server.eventloop.EventLoop` | دالة |
| `بيويلاند_سيرفير_يفينتلوب_يفينت_لوب_أضف_تيمير` | `pywayland.server.eventloop.EventLoop.add_timer` | دالة |
| `بيويلاند_سيرفير_يفينتلوب_يفينت_لوب_أضف_ديستروي_ليستينير` | `pywayland.server.eventloop.EventLoop.add_destroy_listener` | دالة |
| `بيويلاند_سيرفير_يفينتلوب_يفينت_لوب_أضف_سيجنال` | `pywayland.server.eventloop.EventLoop.add_signal` | دالة |
| `بيويلاند_سيرفير_يفينتلوب_يفينت_لوب_أضف_فد` | `pywayland.server.eventloop.EventLoop.add_fd` | دالة |
| `بيويلاند_سيرفير_يفينتلوب_يفينت_لوب_أضف_يدل` | `pywayland.server.eventloop.EventLoop.add_idle` | دالة |
| `بيويلاند_سيرفير_يفينتلوب_يفينت_لوب_تيمير_فونك` | `pywayland.server.eventloop.event_loop_timer_func` | دالة |
| `بيويلاند_سيرفير_يفينتلوب_يفينت_لوب_ديسباتش` | `pywayland.server.eventloop.EventLoop.dispatch` | دالة |
| `بيويلاند_سيرفير_يفينتلوب_يفينت_لوب_ديسباتش_يدل` | `pywayland.server.eventloop.EventLoop.dispatch_idle` | دالة |
| `بيويلاند_سيرفير_يفينتلوب_يفينت_لوب_ديستروي` | `pywayland.server.eventloop.EventLoop.destroy` | دالة |
| `بيويلاند_سيرفير_يفينتلوب_يفينت_لوب_سيجنال_فونك` | `pywayland.server.eventloop.event_loop_signal_func` | دالة |
| `بيويلاند_سيرفير_يفينتلوب_يفينت_لوب_فد_فونك` | `pywayland.server.eventloop.event_loop_fd_func` | دالة |
| `بيويلاند_سيرفير_يفينتلوب_يفينت_لوب_يدل_فونك` | `pywayland.server.eventloop.event_loop_idle_func` | دالة |
| `بيويلاند_في_بويلد_في_كومبيل` | `pywayland.ffi_build.ffi_compile` | دالة |
| `بيويلاند_كلينت_ديسبلي_ديسبلي` | `pywayland.client.display.Display` | دالة |
| `بيويلاند_كلينت_ديسبلي_ديسبلي_اقرأ` | `pywayland.client.display.Display.read` | دالة |
| `بيويلاند_كلينت_ديسبلي_ديسبلي_جلب_فد` | `pywayland.client.display.Display.get_fd` | دالة |
| `بيويلاند_كلينت_ديسبلي_ديسبلي_ديسباتش` | `pywayland.client.display.Display.dispatch` | دالة |
| `بيويلاند_كلينت_ديسبلي_ديسبلي_ديسكونيكت` | `pywayland.client.display.Display.disconnect` | دالة |
| `بيويلاند_كلينت_ديسبلي_ديسبلي_راوندتريب` | `pywayland.client.display.Display.roundtrip` | دالة |
| `بيويلاند_كلينت_ديسبلي_ديسبلي_فلوش` | `pywayland.client.display.Display.flush` | دالة |
| `بيويلاند_كلينت_ديسبلي_ديسبلي_كونيكت` | `pywayland.client.display.Display.connect` | دالة |
| `بيويلاند_كلينت_يفينتكويوي_يفينت_كويوي` | `pywayland.client.eventqueue.EventQueue` | دالة |
| `بيويلاند_كلينت_يفينتكويوي_يفينت_كويوي_ديستروي` | `pywayland.client.eventqueue.EventQueue.destroy` | دالة |
| `بيويلاند_وتيلس_انونيماوس_ملف` | `pywayland.utils.AnonymousFile` | دالة |
| `بيويلاند_وتيلس_انونيماوس_ملف_أغلق` | `pywayland.utils.AnonymousFile.close` | دالة |
| `بيويلاند_وتيلس_انونيماوس_ملف_افتح` | `pywayland.utils.AnonymousFile.open` | دالة |
| `بيويلاند_وتيلس_ول_قائمة_فور_يتش` | `pywayland.utils.wl_list_for_each` | دالة |
| `بيويلاند_وتيلس_ول_كونتينير_من` | `pywayland.utils.wl_container_of` | دالة |
| `بيويلاند_وتيلس_ينسور_فاليد` | `pywayland.utils.ensure_valid` | دالة |
| `بيويلاند_بروتوكول_كور_ارجومينت_TYPE_تشيكينج` | `pywayland.protocol_core.argument.TYPE_CHECKING` | ثابت |
| `بيويلاند_بروتوكول_كور_بروكسي_TYPE_تشيكينج` | `pywayland.protocol_core.proxy.TYPE_CHECKING` | ثابت |
| `بيويلاند_بروتوكول_كور_جلوبالس_TYPE_تشيكينج` | `pywayland.protocol_core.globals.TYPE_CHECKING` | ثابت |
| `بيويلاند_بروتوكول_كور_ريساورك_TYPE_تشيكينج` | `pywayland.protocol_core.resource.TYPE_CHECKING` | ثابت |
| `بيويلاند_بروتوكول_كور_ميساج_TYPE_تشيكينج` | `pywayland.protocol_core.message.TYPE_CHECKING` | ثابت |
| `بيويلاند_بروتوكول_كور_ينتيرفاك_TYPE_تشيكينج` | `pywayland.protocol_core.interface.TYPE_CHECKING` | ثابت |
| `بيويلاند_ديسباتشير_TYPE_تشيكينج` | `pywayland.dispatcher.TYPE_CHECKING` | ثابت |
| `بيويلاند_سكانير_ارجومينت_NO_IFACE_NAME` | `pywayland.scanner.argument.NO_IFACE_NAME` | ثابت |
| `بيويلاند_سكانير_برينتير_BASE_PATH` | `pywayland.scanner.printer.BASE_PATH` | ثابت |
| `بيويلاند_سكانير_برينتير_DOC_WIDTH` | `pywayland.scanner.printer.DOC_WIDTH` | ثابت |
| `بيويلاند_سكانير_برينتير_HEAD_MSG` | `pywayland.scanner.printer.HEAD_MSG` | ثابت |
| `بيويلاند_سكانير_برينتير_RE_DOC` | `pywayland.scanner.printer.RE_DOC` | ثابت |
| `بيويلاند_سكانير_برينتير_TAB_STOP` | `pywayland.scanner.printer.TAB_STOP` | ثابت |
| `بيويلاند_سكانير_ريكويست_NO_IFACE` | `pywayland.scanner.request.NO_IFACE` | ثابت |
| `بيويلاند_سكانير_ريكويست_NO_IFACE_فيرسيون` | `pywayland.scanner.request.NO_IFACE_VERSION` | ثابت |
| `بيويلاند_سيرفير_ديسبلي_TYPE_تشيكينج` | `pywayland.server.display.TYPE_CHECKING` | ثابت |
| `بيويلاند_سيرفير_كلينت_TYPE_تشيكينج` | `pywayland.server.client.TYPE_CHECKING` | ثابت |
| `بيويلاند_سيرفير_ليستينير_TYPE_تشيكينج` | `pywayland.server.listener.TYPE_CHECKING` | ثابت |
| `بيويلاند_سيرفير_يفينتلوب_TYPE_تشيكينج` | `pywayland.server.eventloop.TYPE_CHECKING` | ثابت |
| `بيويلاند_في_بويلد_CDEF` | `pywayland.ffi_build.CDEF` | ثابت |
| `بيويلاند_في_بويلد_ساورك` | `pywayland.ffi_build.SOURCE` | ثابت |
| `بيويلاند_كلينت_ديسبلي_TYPE_تشيكينج` | `pywayland.client.display.TYPE_CHECKING` | ثابت |
| `بيويلاند_كلينت_يفينتكويوي_TYPE_تشيكينج` | `pywayland.client.eventqueue.TYPE_CHECKING` | ثابت |
| `بيويلاند_وتيلس_TYPE_تشيكينج` | `pywayland.utils.TYPE_CHECKING` | ثابت |
