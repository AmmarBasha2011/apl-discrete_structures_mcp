"""مولّد تلقائياً — مكتبة discrete_structures_mcp لـ APL.

مكتبة discrete_structures_mcp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية discrete_structures_mcp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DISCRETE_STRUCTURES_MCP_FUNCS = {
    "ديسكريت_ستروكتوريس_مكب_تولس_الجوريثمس_فيسواليز_بفس_دفس_تول": "discrete_structures_mcp.tools.algorithms.visualize_bfs_dfs_tool",
    "ديسكريت_ستروكتوريس_مكب_تولس_الجوريثمس_فيسواليز_بوبل_رتّب_تول": "discrete_structures_mcp.tools.algorithms.visualize_bubble_sort_tool",
    "ديسكريت_ستروكتوريس_مكب_تولس_الجوريثمس_فيسواليز_بيناري_سيرتش_تول": "discrete_structures_mcp.tools.algorithms.visualize_binary_search_tool",
    "ديسكريت_ستروكتوريس_مكب_تولس_الجوريثمس_فيسواليز_ديجكسترا_تول": "discrete_structures_mcp.tools.algorithms.visualize_dijkstra_tool",
    "ديسكريت_ستروكتوريس_مكب_تولس_الجوريثمس_فيسواليز_كويك_رتّب_تول": "discrete_structures_mcp.tools.algorithms.visualize_quick_sort_tool",
    "ديسكريت_ستروكتوريس_مكب_تولس_الجوريثمس_فيسواليز_ميرج_رتّب_تول": "discrete_structures_mcp.tools.algorithms.visualize_merge_sort_tool",
    "ديسكريت_ستروكتوريس_مكب_تولس_رقم_ثيوري_بريم_فاكتورس_تول": "discrete_structures_mcp.tools.number_theory.prime_factors_tool",
    "ديسكريت_ستروكتوريس_مكب_تولس_رقم_ثيوري_جكد_لكم_تول": "discrete_structures_mcp.tools.number_theory.gcd_lcm_tool",
    "ديسكريت_ستروكتوريس_مكب_تولس_رقم_ثيوري_مودولار_اريثميتيك_تول": "discrete_structures_mcp.tools.number_theory.modular_arithmetic_tool",
    "ديسكريت_ستروكتوريس_مكب_تولس_رقم_ثيوري_هل_بريم_تول": "discrete_structures_mcp.tools.number_theory.is_prime_tool",
    "ديسكريت_ستروكتوريس_مكب_تولس_رقم_ثيوري_يولير_توتيينت_تول": "discrete_structures_mcp.tools.number_theory.euler_totient_tool",
    "ديسكريت_ستروكتوريس_مكب_تولس_كريبتوجرافي_ايس_ينكريبت_ديكريبت_تول": "discrete_structures_mcp.tools.cryptography.aes_encrypt_decrypt_tool",
    "ديسكريت_ستروكتوريس_مكب_تولس_كريبتوجرافي_جينيرات_رسا_مفاتيح_تول": "discrete_structures_mcp.tools.cryptography.generate_rsa_keys_tool",
    "ديسكريت_ستروكتوريس_مكب_تولس_كريبتوجرافي_رسا_ينكريبت_ديكريبت_تول": "discrete_structures_mcp.tools.cryptography.rsa_encrypt_decrypt_tool",
    "ديسكريت_ستروكتوريس_مكب_تولس_كريبتوجرافي_فيجينير_سيفير_تول": "discrete_structures_mcp.tools.cryptography.vigenere_cipher_tool",
    "ديسكريت_ستروكتوريس_مكب_تولس_كريبتوجرافي_كايسار_سيفير_تول": "discrete_structures_mcp.tools.cryptography.caesar_cipher_tool",
    "ديسكريت_ستروكتوريس_مكب_تولس_لوجيك_جينيرات_تروث_تابل_تول": "discrete_structures_mcp.tools.logic.generate_truth_table_tool",
    "ديسكريت_ستروكتوريس_مكب_تولس_لوجيك_سيمبليفي_بولين_تول": "discrete_structures_mcp.tools.logic.simplify_boolean_tool",
    "ديسكريت_ستروكتوريس_مكب_تولس_لوجيك_كونفيرت_إلى_دنف_تول": "discrete_structures_mcp.tools.logic.convert_to_dnf_tool",
    "ديسكريت_ستروكتوريس_مكب_تولس_لوجيك_كونفيرت_إلى_كنف_تول": "discrete_structures_mcp.tools.logic.convert_to_cnf_tool",
    "ديسكريت_ستروكتوريس_مكب_تولس_لوجيك_يفالوات_بولين_تول": "discrete_structures_mcp.tools.logic.evaluate_boolean_tool",
}

DISCRETE_STRUCTURES_MCP_CONSTS = {
}

IMPORT_MODULES = ['discrete_structures_mcp', 'discrete_structures_mcp.tools.algorithms', 'discrete_structures_mcp.tools.cryptography', 'discrete_structures_mcp.tools.logic', 'discrete_structures_mcp.tools.number_theory']
IMPORT_CHECK = r"(?<![\w.])(?:discrete_structures_mcp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DISCRETE_STRUCTURES_MCP_HELP = [
    "# discrete_structures_mcp - مكتبة discrete_structures_mcp للغة APL",
]

_DISCRETE_STRUCTURES_MCP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _discrete_structures_mcp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DISCRETE_STRUCTURES_MCP_CONSTS:
        return DISCRETE_STRUCTURES_MCP_CONSTS[word]
    if word in DISCRETE_STRUCTURES_MCP_FUNCS:
        return DISCRETE_STRUCTURES_MCP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DISCRETE_STRUCTURES_MCP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DISCRETE_STRUCTURES_MCP_TOKEN.sub(_discrete_structures_mcp_replace, text)
