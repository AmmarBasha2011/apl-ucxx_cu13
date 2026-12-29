Last updated: 2026-12-11

# مكتبة ucxx_cu13 للغة APL

مكتبة ucxx للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ucxx`.

## التثبيت

```
عمار مكتبة تحميل ucxx_cu13
```

أو من داخل مشروعك:

```apl
استورد ucxx
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ucxx`، فلازم تكون متسطبة:

```
pip install ucxx-cu13
```

## الكلمات اللي بتضيفها

**70 عنصراً عربياً** (الدوال: 70، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وكسكس_بينتشماركس_باكيندس_أساس_أساس_سيرفير` | `ucxx.benchmarks.backends.base.BaseServer` | دالة |
| `وكسكس_بينتشماركس_باكيندس_أساس_أساس_سيرفير_شغّل` | `ucxx.benchmarks.backends.base.BaseServer.run` | دالة |
| `وكسكس_بينتشماركس_باكيندس_أساس_أساس_كلينت` | `ucxx.benchmarks.backends.base.BaseClient` | دالة |
| `وكسكس_بينتشماركس_باكيندس_أساس_أساس_كلينت_برينت_باكيند_سبيسيفيك_إعداد` | `ucxx.benchmarks.backends.base.BaseClient.print_backend_specific_config` | دالة |
| `وكسكس_بينتشماركس_باكيندس_أساس_أساس_كلينت_شغّل` | `ucxx.benchmarks.backends.base.BaseClient.run` | دالة |
| `وكسكس_بينتشماركس_باكيندس_اسينسيو_اسينسيو_سيرفير` | `ucxx.benchmarks.backends.asyncio.AsyncioServer` | دالة |
| `وكسكس_بينتشماركس_باكيندس_اسينسيو_اسينسيو_سيرفير_سيرف_فوريفير` | `ucxx.benchmarks.backends.asyncio.AsyncioServer.serve_forever` | دالة |
| `وكسكس_بينتشماركس_باكيندس_اسينسيو_اسينسيو_سيرفير_شغّل` | `ucxx.benchmarks.backends.asyncio.AsyncioServer.run` | دالة |
| `وكسكس_بينتشماركس_باكيندس_اسينسيو_اسينسيو_سيرفير_هاندل_تدفق` | `ucxx.benchmarks.backends.asyncio.AsyncioServer.handle_stream` | دالة |
| `وكسكس_بينتشماركس_باكيندس_اسينسيو_اسينسيو_كلينت` | `ucxx.benchmarks.backends.asyncio.AsyncioClient` | دالة |
| `وكسكس_بينتشماركس_باكيندس_اسينسيو_اسينسيو_كلينت_شغّل` | `ucxx.benchmarks.backends.asyncio.AsyncioClient.run` | دالة |
| `وكسكس_بينتشماركس_باكيندس_تورنادو_تورنادو_سيرفير` | `ucxx.benchmarks.backends.tornado.TornadoServer` | دالة |
| `وكسكس_بينتشماركس_باكيندس_تورنادو_تورنادو_سيرفير_شغّل` | `ucxx.benchmarks.backends.tornado.TornadoServer.run` | دالة |
| `وكسكس_بينتشماركس_باكيندس_تورنادو_تورنادو_كلينت` | `ucxx.benchmarks.backends.tornado.TornadoClient` | دالة |
| `وكسكس_بينتشماركس_باكيندس_تورنادو_تورنادو_كلينت_شغّل` | `ucxx.benchmarks.backends.tornado.TornadoClient.run` | دالة |
| `وكسكس_بينتشماركس_باكيندس_سوكيت_سوكيت_سيرفير` | `ucxx.benchmarks.backends.socket.SocketServer` | دالة |
| `وكسكس_بينتشماركس_باكيندس_سوكيت_سوكيت_سيرفير_شغّل` | `ucxx.benchmarks.backends.socket.SocketServer.run` | دالة |
| `وكسكس_بينتشماركس_باكيندس_سوكيت_سوكيت_سيرفير_هاندل_كلينت` | `ucxx.benchmarks.backends.socket.SocketServer.handle_client` | دالة |
| `وكسكس_بينتشماركس_باكيندس_سوكيت_سوكيت_كلينت` | `ucxx.benchmarks.backends.socket.SocketClient` | دالة |
| `وكسكس_بينتشماركس_باكيندس_سوكيت_سوكيت_كلينت_شغّل` | `ucxx.benchmarks.backends.socket.SocketClient.run` | دالة |
| `وكسكس_بينتشماركس_باكيندس_وكسكس_اسينك_UCX_بي_اسينك_سيرفير` | `ucxx.benchmarks.backends.ucxx_async.UCXPyAsyncServer` | دالة |
| `وكسكس_بينتشماركس_باكيندس_وكسكس_اسينك_UCX_بي_اسينك_سيرفير_شغّل` | `ucxx.benchmarks.backends.ucxx_async.UCXPyAsyncServer.run` | دالة |
| `وكسكس_بينتشماركس_باكيندس_وكسكس_اسينك_UCX_بي_اسينك_كلينت` | `ucxx.benchmarks.backends.ucxx_async.UCXPyAsyncClient` | دالة |
| `وكسكس_بينتشماركس_باكيندس_وكسكس_اسينك_UCX_بي_اسينك_كلينت_برينت_باكيند_سبيسيفيك_إعداد` | `ucxx.benchmarks.backends.ucxx_async.UCXPyAsyncClient.print_backend_specific_config` | دالة |
| `وكسكس_بينتشماركس_باكيندس_وكسكس_اسينك_UCX_بي_اسينك_كلينت_شغّل` | `ucxx.benchmarks.backends.ucxx_async.UCXPyAsyncClient.run` | دالة |
| `وكسكس_بينتشماركس_باكيندس_وكسكس_اسينك_ريجيستير_ام_الوكاتورس` | `ucxx.benchmarks.backends.ucxx_async.register_am_allocators` | دالة |
| `وكسكس_بينتشماركس_باكيندس_وكسكس_كور_UCX_بي_كور_سيرفير` | `ucxx.benchmarks.backends.ucxx_core.UCXPyCoreServer` | دالة |
| `وكسكس_بينتشماركس_باكيندس_وكسكس_كور_UCX_بي_كور_سيرفير_شغّل` | `ucxx.benchmarks.backends.ucxx_core.UCXPyCoreServer.run` | دالة |
| `وكسكس_بينتشماركس_باكيندس_وكسكس_كور_UCX_بي_كور_كلينت` | `ucxx.benchmarks.backends.ucxx_core.UCXPyCoreClient` | دالة |
| `وكسكس_بينتشماركس_باكيندس_وكسكس_كور_UCX_بي_كور_كلينت_برينت_باكيند_سبيسيفيك_إعداد` | `ucxx.benchmarks.backends.ucxx_core.UCXPyCoreClient.print_backend_specific_config` | دالة |
| `وكسكس_بينتشماركس_باكيندس_وكسكس_كور_UCX_بي_كور_كلينت_شغّل` | `ucxx.benchmarks.backends.ucxx_core.UCXPyCoreClient.run` | دالة |
| `وكسكس_بينتشماركس_باكيندس_وكسكس_كور_ريجيستير_ام_الوكاتورس` | `ucxx.benchmarks.backends.ucxx_core.register_am_allocators` | دالة |
| `وكسكس_بينتشماركس_سيند_ريكف_بارس_ارجس` | `ucxx.benchmarks.send_recv.parse_args` | دالة |
| `وكسكس_بينتشماركس_سيند_ريكف_سيرفير` | `ucxx.benchmarks.send_recv.server` | دالة |
| `وكسكس_بينتشماركس_سيند_ريكف_كلينت` | `ucxx.benchmarks.send_recv.client` | دالة |
| `وكسكس_بينتشماركس_سيند_ريكف_مين` | `ucxx.benchmarks.send_recv.main` | دالة |
| `وكسكس_بينتشماركس_وتيلس_جلب_الوكاتور` | `ucxx.benchmarks.utils.get_allocator` | دالة |
| `وكسكس_بينتشماركس_وتيلس_ريكف_بيكليد_مسج` | `ucxx.benchmarks.utils.recv_pickled_msg` | دالة |
| `وكسكس_بينتشماركس_وتيلس_سيند_بيكليد_مسج` | `ucxx.benchmarks.utils.send_pickled_msg` | دالة |
| `وكسكس_بينتشماركس_وتيلس_شغّل_كلوستير_سيرفير` | `ucxx.benchmarks.utils.run_cluster_server` | دالة |
| `وكسكس_بينتشماركس_وتيلس_شغّل_كلوستير_وركيرس` | `ucxx.benchmarks.utils.run_cluster_workers` | دالة |
| `وكسكس_كور_إنشاء_ليستينير` | `ucxx.core.create_listener` | دالة |
| `وكسكس_كور_إنشاء_يندبوينت` | `ucxx.core.create_endpoint` | دالة |
| `وكسكس_كور_إنشاء_يندبوينت_فروم_وركير_ادريس` | `ucxx.core.create_endpoint_from_worker_address` | دالة |
| `وكسكس_كور_إيقاف_نوتيفير_ثريد` | `ucxx.core.stop_notifier_thread` | دالة |
| `وكسكس_كور_بروجريس` | `ucxx.core.progress` | دالة |
| `وكسكس_كور_جلب_إعداد` | `ucxx.core.get_config` | دالة |
| `وكسكس_كور_جلب_اكتيف_ترانسبورتس` | `ucxx.core.get_active_transports` | دالة |
| `وكسكس_كور_جلب_وركير_ادريس` | `ucxx.core.get_worker_address` | دالة |
| `وكسكس_كور_جلب_وكب_كونتيكست_معلومات` | `ucxx.core.get_ucp_context_info` | دالة |
| `وكسكس_كور_جلب_وكب_وركير` | `ucxx.core.get_ucp_worker` | دالة |
| `وكسكس_كور_جلب_وكب_وركير_معلومات` | `ucxx.core.get_ucp_worker_info` | دالة |
| `وكسكس_كور_جلب_وكس_ادريس_فروم_بوفير` | `ucxx.core.get_ucx_address_from_buffer` | دالة |
| `وكسكس_كور_جلب_وكس_فيرسيون` | `ucxx.core.get_ucx_version` | دالة |
| `وكسكس_كور_جلب_وكسكس_وركير` | `ucxx.core.get_ucxx_worker` | دالة |
| `وكسكس_كور_ريسيت` | `ucxx.core.reset` | دالة |
| `وكسكس_كور_ريكف` | `ucxx.core.recv` | دالة |
| `وكسكس_كور_كونتينواوس_وكس_بروجريس` | `ucxx.core.continuous_ucx_progress` | دالة |
| `وكسكس_كور_ينيت` | `ucxx.core.init` | دالة |
| `وكسكس_وتيلس_برينت_سيباراتور` | `ucxx.utils.print_separator` | دالة |
| `وكسكس_وتيلس_برينت_مفتاح_قيمة` | `ucxx.utils.print_key_value` | دالة |
| `وكسكس_وتيلس_برينت_مولتي` | `ucxx.utils.print_multi` | دالة |
| `وكسكس_وتيلس_جلب_ادريس` | `ucxx.utils.get_address` | دالة |
| `وكسكس_وتيلس_جلب_وكسبي_لوجير` | `ucxx.utils.get_ucxpy_logger` | دالة |
| `وكسكس_وتيلس_نفتكس_انوتات` | `ucxx.utils.nvtx_annotate` | دالة |
| `وكسكس_وتيلس_همين` | `ucxx.utils.hmean` | دالة |
| `وكسكس_يكسامبليس_بيثون_فوتور_تاسك_اب_بيثون_فوتور_تاسك_ابليكاتيون` | `ucxx.examples.python_future_task_app.PythonFutureTaskApplication` | دالة |
| `وكسكس_يكسامبليس_بيثون_فوتور_تاسك_اب_بيثون_فوتور_تاسك_ابليكاتيون_سوبميت` | `ucxx.examples.python_future_task_app.PythonFutureTaskApplication.submit` | دالة |
| `وكسكس_يكسامبليس_بيثون_فوتور_تاسك_يكسامبل_سوبميت_تاسك` | `ucxx.examples.python_future_task_example.submit_task` | دالة |
| `وكسكس_يكسامبليس_بيثون_فوتور_تاسك_يكسامبل_مين` | `ucxx.examples.python_future_task_example.main` | دالة |
