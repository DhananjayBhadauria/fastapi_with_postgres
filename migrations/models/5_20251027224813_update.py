from tortoise import BaseDBAsyncClient

RUN_IN_TRANSACTION = True


async def upgrade(db: BaseDBAsyncClient) -> str:
    return """
        ALTER TABLE "user" ADD "is_active_again" BOOL NOT NULL DEFAULT True;"""


async def downgrade(db: BaseDBAsyncClient) -> str:
    return """
        ALTER TABLE "user" DROP COLUMN "is_active_again";"""


MODELS_STATE = (
    "eJztlm1v2jAQx79KlFdM6qqW0QftHWFMZSowtWGbWlWRSUywcGwaO21RxXevz0lwEh5Uqq"
    "IVqa8g/7uL737n2PdsRzzAVBwOBI7t79azzVCE1Z+SfmDZaDo1KggSDal2THKPoZAx8qXS"
    "RogKrKQACz8mU0k4UypLKAWR+8qRsNBICSP3CfYkD7Ec6zxu75RMWICfsMgfpxNvRDANSm"
    "mSANbWuidnU611mPypHWG1oedzmkTMOE9ncszZwpswCWqIGY6RxPB6GSeQPmSXVZlXlGZq"
    "XNIUCzEBHqGEykK5r2Tgcwb8VDZCFxjCKl/rx42zxvm308a5ctGZLJSzeVqeqT0N1AR6rj"
    "3XdiRR6qExGm76d4lca4zi1ehy/wo8lXIVXo5qE71cMPjMlnknfhF68ihmoRyrx+Ojow20"
    "/jSvWhfNq5ry+gLVcLWN073dy0z11AZIDUIcIUK3YbgIeB+IO9+CJYT1k5NXIFReaxFqWx"
    "mhH2Mo2ENymeMPZZEkwqtZliMrQIMs9DD/80H3qKoh6DM6y3q3ga/b6bav3Wb3N1QSCXFP"
    "NaKm2wZLXauzilo7rbRi8RLrb8e9sODRuun32pogFzKM9YrGz72xISeUSO4x/uihoLDNcj"
    "UHU2osEZ66CsjDijPG4ZxixNac0MW4SleHKnBXjVx8Om9q5IbGOf3+ZalnTsetfCCDrtNW"
    "h49ulnIiEheP8BVMPRSqpd9K1kR/8p3DXDGaFG5IEIbInzyiOPCWLLzO1/kum6J6VFUQQ6"
    "EmBHVCVdmU1cQx8cer5q/MsnECQ8bncwbboxnsAccCUtpihCiE7OcktpMxAj6NLSBm7vsJ"
    "cCejrFpRYrZiCPt13e+tGcBMSAXkgKkCbwPiywOLEiHvPibWDRSh6tKlksOrdZv/qlxbl3"
    "2nOkHBC5z/fb3MXwBxMw0k"
)
