"""مولّد تلقائياً — مكتبة ucxx_cu13 لـ APL.

مكتبة ucxx للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ucxx، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UCXX_CU13_FUNCS = {
    "وكسكس_بينتشماركس_باكيندس_أساس_أساس_سيرفير": "ucxx.benchmarks.backends.base.BaseServer",
    "وكسكس_بينتشماركس_باكيندس_أساس_أساس_سيرفير_شغّل": "ucxx.benchmarks.backends.base.BaseServer.run",
    "وكسكس_بينتشماركس_باكيندس_أساس_أساس_كلينت": "ucxx.benchmarks.backends.base.BaseClient",
    "وكسكس_بينتشماركس_باكيندس_أساس_أساس_كلينت_برينت_باكيند_سبيسيفيك_إعداد": "ucxx.benchmarks.backends.base.BaseClient.print_backend_specific_config",
    "وكسكس_بينتشماركس_باكيندس_أساس_أساس_كلينت_شغّل": "ucxx.benchmarks.backends.base.BaseClient.run",
    "وكسكس_بينتشماركس_باكيندس_اسينسيو_اسينسيو_سيرفير": "ucxx.benchmarks.backends.asyncio.AsyncioServer",
    "وكسكس_بينتشماركس_باكيندس_اسينسيو_اسينسيو_سيرفير_سيرف_فوريفير": "ucxx.benchmarks.backends.asyncio.AsyncioServer.serve_forever",
    "وكسكس_بينتشماركس_باكيندس_اسينسيو_اسينسيو_سيرفير_شغّل": "ucxx.benchmarks.backends.asyncio.AsyncioServer.run",
    "وكسكس_بينتشماركس_باكيندس_اسينسيو_اسينسيو_سيرفير_هاندل_تدفق": "ucxx.benchmarks.backends.asyncio.AsyncioServer.handle_stream",
    "وكسكس_بينتشماركس_باكيندس_اسينسيو_اسينسيو_كلينت": "ucxx.benchmarks.backends.asyncio.AsyncioClient",
    "وكسكس_بينتشماركس_باكيندس_اسينسيو_اسينسيو_كلينت_شغّل": "ucxx.benchmarks.backends.asyncio.AsyncioClient.run",
    "وكسكس_بينتشماركس_باكيندس_تورنادو_تورنادو_سيرفير": "ucxx.benchmarks.backends.tornado.TornadoServer",
    "وكسكس_بينتشماركس_باكيندس_تورنادو_تورنادو_سيرفير_شغّل": "ucxx.benchmarks.backends.tornado.TornadoServer.run",
    "وكسكس_بينتشماركس_باكيندس_تورنادو_تورنادو_كلينت": "ucxx.benchmarks.backends.tornado.TornadoClient",
    "وكسكس_بينتشماركس_باكيندس_تورنادو_تورنادو_كلينت_شغّل": "ucxx.benchmarks.backends.tornado.TornadoClient.run",
    "وكسكس_بينتشماركس_باكيندس_سوكيت_سوكيت_سيرفير": "ucxx.benchmarks.backends.socket.SocketServer",
    "وكسكس_بينتشماركس_باكيندس_سوكيت_سوكيت_سيرفير_شغّل": "ucxx.benchmarks.backends.socket.SocketServer.run",
    "وكسكس_بينتشماركس_باكيندس_سوكيت_سوكيت_سيرفير_هاندل_كلينت": "ucxx.benchmarks.backends.socket.SocketServer.handle_client",
    "وكسكس_بينتشماركس_باكيندس_سوكيت_سوكيت_كلينت": "ucxx.benchmarks.backends.socket.SocketClient",
    "وكسكس_بينتشماركس_باكيندس_سوكيت_سوكيت_كلينت_شغّل": "ucxx.benchmarks.backends.socket.SocketClient.run",
    "وكسكس_بينتشماركس_باكيندس_وكسكس_اسينك_UCX_بي_اسينك_سيرفير": "ucxx.benchmarks.backends.ucxx_async.UCXPyAsyncServer",
    "وكسكس_بينتشماركس_باكيندس_وكسكس_اسينك_UCX_بي_اسينك_سيرفير_شغّل": "ucxx.benchmarks.backends.ucxx_async.UCXPyAsyncServer.run",
    "وكسكس_بينتشماركس_باكيندس_وكسكس_اسينك_UCX_بي_اسينك_كلينت": "ucxx.benchmarks.backends.ucxx_async.UCXPyAsyncClient",
    "وكسكس_بينتشماركس_باكيندس_وكسكس_اسينك_UCX_بي_اسينك_كلينت_برينت_باكيند_سبيسيفيك_إعداد": "ucxx.benchmarks.backends.ucxx_async.UCXPyAsyncClient.print_backend_specific_config",
    "وكسكس_بينتشماركس_باكيندس_وكسكس_اسينك_UCX_بي_اسينك_كلينت_شغّل": "ucxx.benchmarks.backends.ucxx_async.UCXPyAsyncClient.run",
    "وكسكس_بينتشماركس_باكيندس_وكسكس_اسينك_ريجيستير_ام_الوكاتورس": "ucxx.benchmarks.backends.ucxx_async.register_am_allocators",
    "وكسكس_بينتشماركس_باكيندس_وكسكس_كور_UCX_بي_كور_سيرفير": "ucxx.benchmarks.backends.ucxx_core.UCXPyCoreServer",
    "وكسكس_بينتشماركس_باكيندس_وكسكس_كور_UCX_بي_كور_سيرفير_شغّل": "ucxx.benchmarks.backends.ucxx_core.UCXPyCoreServer.run",
    "وكسكس_بينتشماركس_باكيندس_وكسكس_كور_UCX_بي_كور_كلينت": "ucxx.benchmarks.backends.ucxx_core.UCXPyCoreClient",
    "وكسكس_بينتشماركس_باكيندس_وكسكس_كور_UCX_بي_كور_كلينت_برينت_باكيند_سبيسيفيك_إعداد": "ucxx.benchmarks.backends.ucxx_core.UCXPyCoreClient.print_backend_specific_config",
    "وكسكس_بينتشماركس_باكيندس_وكسكس_كور_UCX_بي_كور_كلينت_شغّل": "ucxx.benchmarks.backends.ucxx_core.UCXPyCoreClient.run",
    "وكسكس_بينتشماركس_باكيندس_وكسكس_كور_ريجيستير_ام_الوكاتورس": "ucxx.benchmarks.backends.ucxx_core.register_am_allocators",
    "وكسكس_بينتشماركس_سيند_ريكف_بارس_ارجس": "ucxx.benchmarks.send_recv.parse_args",
    "وكسكس_بينتشماركس_سيند_ريكف_سيرفير": "ucxx.benchmarks.send_recv.server",
    "وكسكس_بينتشماركس_سيند_ريكف_كلينت": "ucxx.benchmarks.send_recv.client",
    "وكسكس_بينتشماركس_سيند_ريكف_مين": "ucxx.benchmarks.send_recv.main",
    "وكسكس_بينتشماركس_وتيلس_جلب_الوكاتور": "ucxx.benchmarks.utils.get_allocator",
    "وكسكس_بينتشماركس_وتيلس_ريكف_بيكليد_مسج": "ucxx.benchmarks.utils.recv_pickled_msg",
    "وكسكس_بينتشماركس_وتيلس_سيند_بيكليد_مسج": "ucxx.benchmarks.utils.send_pickled_msg",
    "وكسكس_بينتشماركس_وتيلس_شغّل_كلوستير_سيرفير": "ucxx.benchmarks.utils.run_cluster_server",
    "وكسكس_بينتشماركس_وتيلس_شغّل_كلوستير_وركيرس": "ucxx.benchmarks.utils.run_cluster_workers",
    "وكسكس_كور_إنشاء_ليستينير": "ucxx.core.create_listener",
    "وكسكس_كور_إنشاء_يندبوينت": "ucxx.core.create_endpoint",
    "وكسكس_كور_إنشاء_يندبوينت_فروم_وركير_ادريس": "ucxx.core.create_endpoint_from_worker_address",
    "وكسكس_كور_إيقاف_نوتيفير_ثريد": "ucxx.core.stop_notifier_thread",
    "وكسكس_كور_بروجريس": "ucxx.core.progress",
    "وكسكس_كور_جلب_إعداد": "ucxx.core.get_config",
    "وكسكس_كور_جلب_اكتيف_ترانسبورتس": "ucxx.core.get_active_transports",
    "وكسكس_كور_جلب_وركير_ادريس": "ucxx.core.get_worker_address",
    "وكسكس_كور_جلب_وكب_كونتيكست_معلومات": "ucxx.core.get_ucp_context_info",
    "وكسكس_كور_جلب_وكب_وركير": "ucxx.core.get_ucp_worker",
    "وكسكس_كور_جلب_وكب_وركير_معلومات": "ucxx.core.get_ucp_worker_info",
    "وكسكس_كور_جلب_وكس_ادريس_فروم_بوفير": "ucxx.core.get_ucx_address_from_buffer",
    "وكسكس_كور_جلب_وكس_فيرسيون": "ucxx.core.get_ucx_version",
    "وكسكس_كور_جلب_وكسكس_وركير": "ucxx.core.get_ucxx_worker",
    "وكسكس_كور_ريسيت": "ucxx.core.reset",
    "وكسكس_كور_ريكف": "ucxx.core.recv",
    "وكسكس_كور_كونتينواوس_وكس_بروجريس": "ucxx.core.continuous_ucx_progress",
    "وكسكس_كور_ينيت": "ucxx.core.init",
    "وكسكس_وتيلس_برينت_سيباراتور": "ucxx.utils.print_separator",
    "وكسكس_وتيلس_برينت_مفتاح_قيمة": "ucxx.utils.print_key_value",
    "وكسكس_وتيلس_برينت_مولتي": "ucxx.utils.print_multi",
    "وكسكس_وتيلس_جلب_ادريس": "ucxx.utils.get_address",
    "وكسكس_وتيلس_جلب_وكسبي_لوجير": "ucxx.utils.get_ucxpy_logger",
    "وكسكس_وتيلس_نفتكس_انوتات": "ucxx.utils.nvtx_annotate",
    "وكسكس_وتيلس_همين": "ucxx.utils.hmean",
    "وكسكس_يكسامبليس_بيثون_فوتور_تاسك_اب_بيثون_فوتور_تاسك_ابليكاتيون": "ucxx.examples.python_future_task_app.PythonFutureTaskApplication",
    "وكسكس_يكسامبليس_بيثون_فوتور_تاسك_اب_بيثون_فوتور_تاسك_ابليكاتيون_سوبميت": "ucxx.examples.python_future_task_app.PythonFutureTaskApplication.submit",
    "وكسكس_يكسامبليس_بيثون_فوتور_تاسك_يكسامبل_سوبميت_تاسك": "ucxx.examples.python_future_task_example.submit_task",
    "وكسكس_يكسامبليس_بيثون_فوتور_تاسك_يكسامبل_مين": "ucxx.examples.python_future_task_example.main",
}

UCXX_CU13_CONSTS = {
}

IMPORT_MODULES = ['ucxx', 'ucxx.benchmarks.backends.asyncio', 'ucxx.benchmarks.backends.base', 'ucxx.benchmarks.backends.socket', 'ucxx.benchmarks.backends.tornado', 'ucxx.benchmarks.backends.ucxx_async', 'ucxx.benchmarks.backends.ucxx_core', 'ucxx.benchmarks.send_recv', 'ucxx.benchmarks.utils', 'ucxx.core', 'ucxx.examples.python_future_task_app', 'ucxx.examples.python_future_task_example', 'ucxx.utils']
IMPORT_CHECK = r"(?<![\w.])(?:ucxx)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UCXX_CU13_HELP = [
    "# ucxx_cu13 - مكتبة ucxx للغة APL",
]

_UCXX_CU13_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ucxx_cu13_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in UCXX_CU13_CONSTS:
        return UCXX_CU13_CONSTS[word]
    if word in UCXX_CU13_FUNCS:
        return UCXX_CU13_FUNCS[word] + (open_paren or "")
    return match.group(0)


def UCXX_CU13_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _UCXX_CU13_TOKEN.sub(_ucxx_cu13_replace, text)
