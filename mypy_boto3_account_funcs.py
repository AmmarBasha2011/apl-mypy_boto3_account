"""مولّد تلقائياً — مكتبة mypy_boto3_account لـ APL.

مكتبة mypy_boto3_account للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mypy_boto3_account، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MYPY_BOTO3_ACCOUNT_FUNCS = {
    "مكتبة_باجيناتور_قائمة_ريجيونس_باجيناتور": "mypy_boto3_account.paginator.ListRegionsPaginator",
    "مكتبة_باجيناتور_قائمة_ريجيونس_باجيناتور_باجينات": "mypy_boto3_account.paginator.ListRegionsPaginator.paginate",
    "مكتبة_كلينت_اكاونت_كلينت": "mypy_boto3_account.client.AccountClient",
    "مكتبة_كلينت_اكاونت_كلينت_احذف_التيرنات_كونتاكت": "mypy_boto3_account.client.AccountClient.delete_alternate_contact",
    "مكتبة_كلينت_اكاونت_كلينت_احذف_مبا_كونفيجوراتيون": "mypy_boto3_account.client.AccountClient.delete_mpa_configuration",
    "مكتبة_كلينت_اكاونت_كلينت_اكسيبت_بريماري_يميل_حدّث": "mypy_boto3_account.client.AccountClient.accept_primary_email_update",
    "مكتبة_كلينت_اكاونت_كلينت_بدء_بريماري_يميل_حدّث": "mypy_boto3_account.client.AccountClient.start_primary_email_update",
    "مكتبة_كلينت_اكاونت_كلينت_بوت_اكاونت_اسم": "mypy_boto3_account.client.AccountClient.put_account_name",
    "مكتبة_كلينت_اكاونت_كلينت_بوت_التيرنات_كونتاكت": "mypy_boto3_account.client.AccountClient.put_alternate_contact",
    "مكتبة_كلينت_اكاونت_كلينت_بوت_كونتاكت_ينفورماتيون": "mypy_boto3_account.client.AccountClient.put_contact_information",
    "مكتبة_كلينت_اكاونت_كلينت_بوت_مبا_كونفيجوراتيون": "mypy_boto3_account.client.AccountClient.put_mpa_configuration",
    "مكتبة_كلينت_اكاونت_كلينت_جلب_اكاونت_ينفورماتيون": "mypy_boto3_account.client.AccountClient.get_account_information",
    "مكتبة_كلينت_اكاونت_كلينت_جلب_التيرنات_كونتاكت": "mypy_boto3_account.client.AccountClient.get_alternate_contact",
    "مكتبة_كلينت_اكاونت_كلينت_جلب_باجيناتور": "mypy_boto3_account.client.AccountClient.get_paginator",
    "مكتبة_كلينت_اكاونت_كلينت_جلب_بريماري_يميل": "mypy_boto3_account.client.AccountClient.get_primary_email",
    "مكتبة_كلينت_اكاونت_كلينت_جلب_بريماري_يميل_حدّث_ستاتوس": "mypy_boto3_account.client.AccountClient.get_primary_email_update_status",
    "مكتبة_كلينت_اكاونت_كلينت_جلب_جوف_كلاود_اكاونت_ينفورماتيون": "mypy_boto3_account.client.AccountClient.get_gov_cloud_account_information",
    "مكتبة_كلينت_اكاونت_كلينت_جلب_ريجيون_وبت_ستاتوس": "mypy_boto3_account.client.AccountClient.get_region_opt_status",
    "مكتبة_كلينت_اكاونت_كلينت_جلب_كونتاكت_ينفورماتيون": "mypy_boto3_account.client.AccountClient.get_contact_information",
    "مكتبة_كلينت_اكاونت_كلينت_جلب_مبا_كونفيجوراتيون": "mypy_boto3_account.client.AccountClient.get_mpa_configuration",
    "مكتبة_كلينت_اكاونت_كلينت_جينيرات_بريسيجنيد_ورل": "mypy_boto3_account.client.AccountClient.generate_presigned_url",
    "مكتبة_كلينت_اكاونت_كلينت_ديسابل_ريجيون": "mypy_boto3_account.client.AccountClient.disable_region",
    "مكتبة_كلينت_اكاونت_كلينت_سيند_فون_رقم_فيريفيكاتيون": "mypy_boto3_account.client.AccountClient.send_phone_number_verification",
    "مكتبة_كلينت_اكاونت_كلينت_فيريفي_فون_رقم": "mypy_boto3_account.client.AccountClient.verify_phone_number",
    "مكتبة_كلينت_اكاونت_كلينت_قائمة_ريجيونس": "mypy_boto3_account.client.AccountClient.list_regions",
    "مكتبة_كلينت_اكاونت_كلينت_كان_باجينات": "mypy_boto3_account.client.AccountClient.can_paginate",
    "مكتبة_كلينت_اكاونت_كلينت_ينابل_ريجيون": "mypy_boto3_account.client.AccountClient.enable_region",
    "مكتبة_كلينت_يكسيبتيونس": "mypy_boto3_account.client.Exceptions",
    "مكتبة_نوع_ديفس_احذف_التيرنات_كونتاكت_ريكويست_نوع_ديف": "mypy_boto3_account.type_defs.DeleteAlternateContactRequestTypeDef",
    "مكتبة_نوع_ديفس_احذف_مبا_كونفيجوراتيون_ريسبونس_نوع_ديف": "mypy_boto3_account.type_defs.DeleteMpaConfigurationResponseTypeDef",
    "مكتبة_نوع_ديفس_احذف_مبا_كونفيجوراتيون_ريكويست_نوع_ديف": "mypy_boto3_account.type_defs.DeleteMpaConfigurationRequestTypeDef",
    "مكتبة_نوع_ديفس_اكسيبت_بريماري_يميل_حدّث_ريسبونس_نوع_ديف": "mypy_boto3_account.type_defs.AcceptPrimaryEmailUpdateResponseTypeDef",
    "مكتبة_نوع_ديفس_اكسيبت_بريماري_يميل_حدّث_ريكويست_نوع_ديف": "mypy_boto3_account.type_defs.AcceptPrimaryEmailUpdateRequestTypeDef",
    "مكتبة_نوع_ديفس_التيرنات_كونتاكت_نوع_ديف": "mypy_boto3_account.type_defs.AlternateContactTypeDef",
    "مكتبة_نوع_ديفس_باجيناتور_إعداد_نوع_ديف": "mypy_boto3_account.type_defs.PaginatorConfigTypeDef",
    "مكتبة_نوع_ديفس_بدء_بريماري_يميل_حدّث_ريسبونس_نوع_ديف": "mypy_boto3_account.type_defs.StartPrimaryEmailUpdateResponseTypeDef",
    "مكتبة_نوع_ديفس_بدء_بريماري_يميل_حدّث_ريكويست_نوع_ديف": "mypy_boto3_account.type_defs.StartPrimaryEmailUpdateRequestTypeDef",
    "مكتبة_نوع_ديفس_بريماري_يميل_مبا_ستاتوس_نوع_ديف": "mypy_boto3_account.type_defs.PrimaryEmailMpaStatusTypeDef",
    "مكتبة_نوع_ديفس_بوت_اكاونت_اسم_ريكويست_نوع_ديف": "mypy_boto3_account.type_defs.PutAccountNameRequestTypeDef",
    "مكتبة_نوع_ديفس_بوت_التيرنات_كونتاكت_ريكويست_نوع_ديف": "mypy_boto3_account.type_defs.PutAlternateContactRequestTypeDef",
    "مكتبة_نوع_ديفس_بوت_كونتاكت_ينفورماتيون_ريكويست_نوع_ديف": "mypy_boto3_account.type_defs.PutContactInformationRequestTypeDef",
    "مكتبة_نوع_ديفس_بوت_مبا_كونفيجوراتيون_ريسبونس_نوع_ديف": "mypy_boto3_account.type_defs.PutMpaConfigurationResponseTypeDef",
    "مكتبة_نوع_ديفس_بوت_مبا_كونفيجوراتيون_ريكويست_نوع_ديف": "mypy_boto3_account.type_defs.PutMpaConfigurationRequestTypeDef",
    "مكتبة_نوع_ديفس_جلب_اكاونت_ينفورماتيون_ريسبونس_نوع_ديف": "mypy_boto3_account.type_defs.GetAccountInformationResponseTypeDef",
    "مكتبة_نوع_ديفس_جلب_اكاونت_ينفورماتيون_ريكويست_نوع_ديف": "mypy_boto3_account.type_defs.GetAccountInformationRequestTypeDef",
    "مكتبة_نوع_ديفس_جلب_التيرنات_كونتاكت_ريسبونس_نوع_ديف": "mypy_boto3_account.type_defs.GetAlternateContactResponseTypeDef",
    "مكتبة_نوع_ديفس_جلب_التيرنات_كونتاكت_ريكويست_نوع_ديف": "mypy_boto3_account.type_defs.GetAlternateContactRequestTypeDef",
    "مكتبة_نوع_ديفس_جلب_بريماري_يميل_حدّث_ستاتوس_ريسبونس_نوع_ديف": "mypy_boto3_account.type_defs.GetPrimaryEmailUpdateStatusResponseTypeDef",
    "مكتبة_نوع_ديفس_جلب_بريماري_يميل_حدّث_ستاتوس_ريكويست_نوع_ديف": "mypy_boto3_account.type_defs.GetPrimaryEmailUpdateStatusRequestTypeDef",
    "مكتبة_نوع_ديفس_جلب_بريماري_يميل_ريسبونس_نوع_ديف": "mypy_boto3_account.type_defs.GetPrimaryEmailResponseTypeDef",
    "مكتبة_نوع_ديفس_جلب_بريماري_يميل_ريكويست_نوع_ديف": "mypy_boto3_account.type_defs.GetPrimaryEmailRequestTypeDef",
    "مكتبة_نوع_ديفس_جلب_جوف_كلاود_اكاونت_ينفورماتيون_ريسبونس_نوع_ديف": "mypy_boto3_account.type_defs.GetGovCloudAccountInformationResponseTypeDef",
    "مكتبة_نوع_ديفس_جلب_جوف_كلاود_اكاونت_ينفورماتيون_ريكويست_نوع_ديف": "mypy_boto3_account.type_defs.GetGovCloudAccountInformationRequestTypeDef",
    "مكتبة_نوع_ديفس_جلب_ريجيون_وبت_ستاتوس_ريسبونس_نوع_ديف": "mypy_boto3_account.type_defs.GetRegionOptStatusResponseTypeDef",
    "مكتبة_نوع_ديفس_جلب_ريجيون_وبت_ستاتوس_ريكويست_نوع_ديف": "mypy_boto3_account.type_defs.GetRegionOptStatusRequestTypeDef",
    "مكتبة_نوع_ديفس_جلب_كونتاكت_ينفورماتيون_ريسبونس_نوع_ديف": "mypy_boto3_account.type_defs.GetContactInformationResponseTypeDef",
    "مكتبة_نوع_ديفس_جلب_كونتاكت_ينفورماتيون_ريكويست_نوع_ديف": "mypy_boto3_account.type_defs.GetContactInformationRequestTypeDef",
    "مكتبة_نوع_ديفس_جلب_مبا_كونفيجوراتيون_ريسبونس_نوع_ديف": "mypy_boto3_account.type_defs.GetMpaConfigurationResponseTypeDef",
    "مكتبة_نوع_ديفس_ديسابل_ريجيون_ريكويست_نوع_ديف": "mypy_boto3_account.type_defs.DisableRegionRequestTypeDef",
    "مكتبة_نوع_ديفس_ريجيون_نوع_ديف": "mypy_boto3_account.type_defs.RegionTypeDef",
    "مكتبة_نوع_ديفس_ريسبونس_ميتاداتا_نوع_ديف": "mypy_boto3_account.type_defs.ResponseMetadataTypeDef",
    "مكتبة_نوع_ديفس_سيند_فون_رقم_فيريفيكاتيون_ريسبونس_نوع_ديف": "mypy_boto3_account.type_defs.SendPhoneNumberVerificationResponseTypeDef",
    "مكتبة_نوع_ديفس_سيند_فون_رقم_فيريفيكاتيون_ريكويست_نوع_ديف": "mypy_boto3_account.type_defs.SendPhoneNumberVerificationRequestTypeDef",
    "مكتبة_نوع_ديفس_فيريفي_فون_رقم_ريسبونس_نوع_ديف": "mypy_boto3_account.type_defs.VerifyPhoneNumberResponseTypeDef",
    "مكتبة_نوع_ديفس_فيريفي_فون_رقم_ريكويست_نوع_ديف": "mypy_boto3_account.type_defs.VerifyPhoneNumberRequestTypeDef",
    "مكتبة_نوع_ديفس_قائمة_ريجيونس_ريسبونس_نوع_ديف": "mypy_boto3_account.type_defs.ListRegionsResponseTypeDef",
    "مكتبة_نوع_ديفس_قائمة_ريجيونس_ريكويست_باجينات_نوع_ديف": "mypy_boto3_account.type_defs.ListRegionsRequestPaginateTypeDef",
    "مكتبة_نوع_ديفس_قائمة_ريجيونس_ريكويست_نوع_ديف": "mypy_boto3_account.type_defs.ListRegionsRequestTypeDef",
    "مكتبة_نوع_ديفس_كونتاكت_ينفورماتيون_نوع_ديف": "mypy_boto3_account.type_defs.ContactInformationTypeDef",
    "مكتبة_نوع_ديفس_كونفيجوراتيون_ريكويست_ديتيلس_نوع_ديف": "mypy_boto3_account.type_defs.ConfigurationRequestDetailsTypeDef",
    "مكتبة_نوع_ديفس_يمبتي_ريسبونس_ميتاداتا_نوع_ديف": "mypy_boto3_account.type_defs.EmptyResponseMetadataTypeDef",
    "مكتبة_نوع_ديفس_ينابل_ريجيون_ريكويست_نوع_ديف": "mypy_boto3_account.type_defs.EnableRegionRequestTypeDef",
}

MYPY_BOTO3_ACCOUNT_CONSTS = {
    "مكتبة_باجيناتور_TYPE_تشيكينج": "mypy_boto3_account.paginator.TYPE_CHECKING",
}

IMPORT_MODULES = ['mypy_boto3_account', 'mypy_boto3_account.client', 'mypy_boto3_account.paginator', 'mypy_boto3_account.type_defs']
IMPORT_CHECK = r"(?<![\w.])(?:mypy_boto3_account)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MYPY_BOTO3_ACCOUNT_HELP = [
    "# mypy_boto3_account - مكتبة mypy_boto3_account للغة APL",
]

_MYPY_BOTO3_ACCOUNT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mypy_boto3_account_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MYPY_BOTO3_ACCOUNT_CONSTS:
        return MYPY_BOTO3_ACCOUNT_CONSTS[word]
    if word in MYPY_BOTO3_ACCOUNT_FUNCS:
        return MYPY_BOTO3_ACCOUNT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MYPY_BOTO3_ACCOUNT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MYPY_BOTO3_ACCOUNT_TOKEN.sub(_mypy_boto3_account_replace, text)
