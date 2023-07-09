#!/usr/bin/env python3
import json
import uuid
from datetime import datetime, timedelta

import bumper


class VacBotDevice(object):
    def __init__(
            self, did="", vac_bot_device_class="", resource="", name="", nick="", company=""
    ):
        self.vac_bot_device_class = vac_bot_device_class
        self.company = company
        self.did = did
        self.name = name
        self.nick = nick
        self.resource = resource
        self.mqtt_connection = False
        self.xmpp_connection = False

    def asdict(self):
        return {
            "class": self.vac_bot_device_class,
            "company": self.company,
            "did": self.did,
            "name": self.name,
            "nick": self.nick,
            "resource": self.resource,
            "mqtt_connection": self.mqtt_connection,
            "xmpp_connection": self.xmpp_connection,
        }


class BumperUser(object):
    def __init__(self, userid=""):
        self.userid = userid
        self.devices = []
        self.bots = []

    def asdict(self):
        return {"userid": self.userid, "devices": self.devices, "bots": self.bots}


class GlobalVacBotDevice(VacBotDevice):  # EcoVacs Home
    UILogicId = ""
    ota = True
    updateInfo = {"changeLog": "", "needUpdate": False}
    icon = ""
    deviceName = ""


class VacBotClient(object):
    def __init__(self, userid="", realm="", token=""):
        self.userid = userid
        self.realm = realm
        self.resource = token
        self.mqtt_connection = False
        self.xmpp_connection = False

    def asdict(self):
        return {
            "userid": self.userid,
            "realm": self.realm,
            "resource": self.resource,
            "mqtt_connection": self.mqtt_connection,
            "xmpp_connection": self.xmpp_connection,
        }


class EcoVacs_Login:
    accessToken = ""
    country = ""
    email = ""
    uid = ""
    username = ""

    def toJSON(self):
        return json.dumps(
            self, default=lambda o: o.__dict__, sort_keys=False
        )  # , indent=4)


class EcoVacsHome_Login(EcoVacs_Login):
    loginName = ""
    mobile = ""
    ucUid = ""


class OAuth:
    access_token = ""
    expire_at = ""
    refresh_token = ""
    userId = ""

    def __init__(self, **entries):
        self.__dict__.update(entries)

    @classmethod
    def create_new(cls, userId: str):
        oauth = OAuth()
        oauth.userId = userId
        oauth.access_token = uuid.uuid4().hex
        oauth.expire_at = "{}".format(datetime.utcnow() + timedelta(days=bumper.oauth_validity_days))
        oauth.refresh_token = uuid.uuid4().hex
        return oauth

    def toDB(self):
        return self.__dict__

    def toResponse(self):
        data = self.__dict__
        data["expire_at"] = bumper.ConfServer.ConfServer_GeneralFunctions().get_milli_time(
            datetime.fromisoformat(self.expire_at).timestamp())
        return data


# EcoVacs Home Product IOT Map - 2021-04-15
# https://portal-ww.ecouser.net/api/pim/product/getProductIotMap
EcoVacsHomeProducts = [
        {
            "classid": "l5j1rh",
            "product": {
                "UILogicId": "DS_3",
                "_id": "5b504aee9bc911000158b18b",
                "icon": "5b67c0ada8a1e00001f497ff",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/5b67c0ada8a1e00001f497ff",
                "materialNo": "702-0000-0216",
                "model": "DS35-WK",
                "name": "DS35",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": False
                }
            }
        },
        {
            "classid": "lbw54s",
            "product": {
                "UILogicId": "DE_5G",
                "_id": "5b65671e2abf710001721e87",
                "icon": "5b65671ea8a1e00001f497fb",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/5b65671ea8a1e00001f497fb",
                "materialNo": "110-1711-0001",
                "model": "DE55",
                "name": "DE55",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": False
                }
            }
        },
        {
            "classid": "d2i688",
            "product": {
                "UILogicId": "DK_39",
                "_id": "5ad9895ab6040a00015aa004",
                "icon": "5ad9e7dcb6040a00015aa008",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/5ad9e7dcb6040a00015aa008",
                "materialNo": "110-1715-0101\t",
                "model": "DK39-AE\t",
                "name": "DK39",
                "ota": False,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": False
                }
            }
        },
        {
            "classid": "mecx5a",
            "product": {
                "UILogicId": "DU_3",
                "_id": "5dc28006e1e94e0001365ec7",
                "icon": "5dc280068c8297000142ae88",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/5dc280068c8297000142ae88",
                "materialNo": "130-6311-1701",
                "model": "DU33MAX",
                "name": "DEEBOT N3 Max",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "e13cc9",
            "product": {
                "UILogicId": "DV_33_P",
                "_id": "5e65f918596374fab3346938",
                "icon": "606421adf0883000082c642d",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/606421adf0883000082c642d",
                "materialNo": "110-1920-0101",
                "model": "DV66_S",
                "name": "DEEBOT N5S HERO",
                "ota": True,
                "smartType": "QRP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "byahsh",
            "product": {
                "UILogicId": "DS_3",
                "_id": "5b504bc49bc911000158b190",
                "icon": "5b9765f5988afd0001861e11",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/5b9765f5988afd0001861e11",
                "materialNo": "702-0000-0214",
                "model": "DS37-QG",
                "name": "DS37",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": False
                }
            }
        },
        {
            "classid": "xtortc",
            "product": {
                "UILogicId": "DX_3",
                "_id": "5bdfe88eebcd570001d60405",
                "icon": "6062784428c3b800084e4c02",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/6062784428c3b800084e4c02",
                "materialNo": "110-1816-0001",
                "model": "DX33-PE",
                "name": "DEEBOT T5 Fun",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "48p0hs",
            "product": {
                "UILogicId": "DV_3",
                "_id": "5c6a20d54f3d870001b10315",
                "icon": "5c9c1f6d060eca0001fdffbd",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/5c9c1f6d060eca0001fdffbd",
                "materialNo": "110-1825-0001",
                "model": "DV33",
                "name": "DEEBOT N5 FUN",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "tmhq3x",
            "product": {
                "UILogicId": "DV_5",
                "_id": "5c6a22004f3d870001b1031d",
                "icon": "5d0ae420a3ae3700019ec45f",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/5d0ae420a3ae3700019ec45f",
                "materialNo": "110-1825-0005",
                "model": "DV66",
                "name": "DEEBOT N5 HERO",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "2q15j8",
            "product": {
                "UILogicId": "AA_50",
                "_id": "5c8f46ac0aa6480001676143",
                "icon": "5d2c620934e1df0001b50f1a",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/5d2c620934e1df0001b50f1a",
                "materialNo": "113-1832-0001",
                "model": "AA50",
                "name": "ATMOBOT Pro",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": False
                }
            }
        },
        {
            "classid": "5bg5bg",
            "product": {
                "UILogicId": "ATMOBOT_ANDY",
                "_id": "5de8bcf2cf9cfb0001e79aa0",
                "icon": "6049b26698318f000894a220",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/6049b26698318f000894a220",
                "materialNo": "113-1912-0001",
                "model": "ANDY",
                "name": "ANDY",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": False
                }
            }
        },
        {
            "classid": "wbueya",
            "product": {
                "UILogicId": "DK_3",
                "_id": "5aab85d5b62ce30001f9a708",
                "icon": "5aab85d4b62ce30001f9a707",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/5aab85d4b62ce30001f9a707",
                "materialNo": "110-1715-0002",
                "model": "DK3",
                "name": "DK3系列",
                "ota": False,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": False
                }
            }
        },
        {
            "classid": "eazo2f",
            "product": {
                "UILogicId": "DX_93",
                "_id": "5c6bcecbe0bd76000156d296",
                "icon": "6062786ad098070008381fbd",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/6062786ad098070008381fbd",
                "materialNo": "110-1816-0003",
                "model": "DX96-IB",
                "name": "DEEBOT T5 Hero",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "db87rf",
            "product": {
                "UILogicId": "DR_935",
                "_id": "5bc00247c35dbf0001f54038",
                "icon": "5e8d97e8a4401ce0295bdfc4",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/5e8d97e8a4401ce0295bdfc4",
                "materialNo": "110-1815-0001",
                "model": "DG70",
                "name": "DG70",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": False,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "7gc1lj",
            "product": {
                "UILogicId": "DN_3",
                "_id": "5b9245d02abf710001721ebe",
                "icon": "5bbdcbb116906b000185945c",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/5bbdcbb116906b000185945c",
                "materialNo": "110-1716-0501",
                "model": "DN39",
                "name": "DN39",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": False
                }
            }
        },
        {
            "classid": "139",
            "product": {
                "UILogicId": "DR_930",
                "_id": "5bbddca716906b0001859466",
                "icon": "5c8f43afad5fc1000163068b",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/5c8f43afad5fc1000163068b",
                "materialNo": "110-1602-0001",
                "model": "DG36",
                "name": "DG36",
                "ota": True,
                "smartType": "HK_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "a1ncBp6vYhN",
            "product": {
                "UILogicId": "DX_65",
                "_id": "5c00e59663167900018a0fef",
                "icon": "6062785f5730a00008e787ca",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/6062785f5730a00008e787ca",
                "materialNo": "110-1819-0003",
                "model": "DX65-QB",
                "name": "DEEBOT T5 Max",
                "ota": True,
                "smartType": "FY_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": False,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "at4mo2",
            "product": {
                "UILogicId": "DV_3",
                "_id": "5c6a219ee0bd76000156d204",
                "icon": "5cb960d9cb9f290001fe62db",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/5cb960d9cb9f290001fe62db",
                "materialNo": "110-1825-0002",
                "model": "DV37",
                "name": "DEEBOT N5 NEO",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "9haq69",
            "product": {
                "UILogicId": "DO_3",
                "_id": "5d898e429c221b00013b6425",
                "icon": "5dd4ef9ee1e94e0001366513",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/5dd4ef9ee1e94e0001366513",
                "materialNo": "130-6211-0605",
                "model": "DF45-MF",
                "name": "DF45-MF",
                "ota": False,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": False
                }
            }
        },
        {
            "classid": "q33erh",
            "product": {
                "UILogicId": "AT80",
                "_id": "5de9b5d7cf9cfb0001e79acc",
                "icon": "60370519e319110008dd3174",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/60370519e319110008dd3174",
                "materialNo": "117-1923-0001",
                "model": "AT80",
                "name": "Aaron",
                "ota": False,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": False
                }
            }
        },
        {
            "classid": "er53yv",
            "product": {
                "UILogicId": "ATMOBOT_AVA",
                "_id": "5de9b4c05a88890001a32f8b",
                "icon": "6049b289590866000824d314",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/6049b289590866000824d314",
                "materialNo": "113-1929-0003",
                "model": "AVA",
                "name": "AVA",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": False
                }
            }
        },
        {
            "classid": "a1nNMoAGAsH",
            "product": {
                "UILogicId": "DT_8A",
                "_id": "5e1d3590d1c5c40001bb85e2",
                "icon": "604efd5fa2b4b10008390965",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/604efd5fa2b4b10008390965",
                "materialNo": "110-1921-0003",
                "model": "T8",
                "name": "DEEBOT T8 MAX",
                "ota": True,
                "smartType": "FY_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": False,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "sw8yq9",
            "product": {
                "UILogicId": "DS_3",
                "_id": "5e0598b55a88890001a334b5",
                "icon": "606425390edcb000094199d5",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/606425390edcb000094199d5",
                "materialNo": "130-6307-0601",
                "model": "DL33",
                "name": "DL33 MAX",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": False
                }
            }
        },
        {
            "classid": "vdehg6",
            "product": {
                "UILogicId": "DX_AI",
                "_id": "5eb3b85b88e31f42734890e8",
                "icon": "604efe2f0edcb000094199b6",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/604efe2f0edcb000094199b6",
                "materialNo": "110-1913-0301",
                "model": "DXAIS",
                "name": "DEEBOT T8 AIVI +",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": False,
                    "tmjl": False
                }
            }
        },
        {
            "classid": "kq7eai",
            "product": {
                "UILogicId": "U2_HIGH",
                "_id": "5e85909528c3567beffc2d4c",
                "icon": "60642237a2b4b1000839097c",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/60642237a2b4b1000839097c",
                "materialNo": "130-6225-0602",
                "model": "U2_H",
                "name": "DEEBOT U2 Pro",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "5kr3fj",
            "product": {
                "UILogicId": "DO_3",
                "_id": "5af14e606b16800001c28b4a",
                "icon": "5b39cfbf1a8b5900017072f7",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/5b39cfbf1a8b5900017072f7",
                "materialNo": "702-0000-0186",
                "model": "DO3",
                "name": "DO3系列",
                "ota": False,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": False
                }
            }
        },
        {
            "classid": "89kr00",
            "product": {
                "UILogicId": "AT_01",
                "_id": "5d2c5c1b34e1df0001b50f16",
                "icon": "5d3ad2f334e1df0001b51111",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/5d3ad2f334e1df0001b51111",
                "materialNo": "702-0000-0226",
                "model": "AT01",
                "name": "空气检测仪",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": False
                }
            }
        },
        {
            "classid": "u2g3yv",
            "product": {
                "UILogicId": "U2_LOW",
                "_id": "5e85938ca4401c6ff75bdfae",
                "icon": "6064254a5730a00008e787cf",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/6064254a5730a00008e787cf",
                "materialNo": "130-6225-0604",
                "model": "DO33S",
                "name": "DO33S",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": False
                }
            }
        },
        {
            "classid": "2vxvjm",
            "product": {
                "UILogicId": "DN_3",
                "_id": "5aaf48c1b62ce30001f9a747",
                "icon": "5aaf5050b62ce30001f9a749",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/5aaf5050b62ce30001f9a749",
                "materialNo": "110-1716-0001",
                "model": "DN3",
                "name": "DN3系列",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": False
                }
            }
        },
        {
            "classid": "no61kx",
            "product": {
                "UILogicId": "DT_8",
                "_id": "5e1d364cd1c5c40001bb85e9",
                "icon": "604efdc8a2b4b10008390966",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/604efdc8a2b4b10008390966",
                "materialNo": "110-1921-0101",
                "model": "T8MOPPING",
                "name": "DEEBOT T8 POWER",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": False
                }
            }
        },
        {
            "classid": "aq45m2",
            "product": {
                "UILogicId": "DV_5",
                "_id": "5c233d6ae9cd2d00013e5a42",
                "icon": "5d133960a3ae3700019ec5fa",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/5d133960a3ae3700019ec5fa",
                "materialNo": "110-1825-0003",
                "model": "DV63",
                "name": "DEEBOT N5 MAX",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "o720x5",
            "product": {
                "UILogicId": "DX_93",
                "_id": "5c6bcb30e0bd76000156d292",
                "icon": "606278b0e6e9af000874f02a",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/606278b0e6e9af000874f02a",
                "materialNo": "110-1816-0006",
                "model": "DX93",
                "name": "DEEBOT T5 Power",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "vgba3u",
            "product": {
                "UILogicId": "DU_3",
                "_id": "5c9ddc7bda94f10001962b57",
                "icon": "5ce5f063463695000198c31d",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/5ce5f063463695000198c31d",
                "materialNo": "130-6311-0202",
                "model": "DU63",
                "name": "DEEBOT N3 Power",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "a1APxIBQaT1",
            "product": {
                "UILogicId": "DJ_65",
                "_id": "5d5b491460ea8c0001550ac0",
                "icon": "5dba3267e1e94e0001365d2a",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/5dba3267e1e94e0001365d2a",
                "materialNo": "110-1825-0011",
                "model": "DJ65飞燕",
                "name": "DEEBOT N5 POWER",
                "ota": True,
                "smartType": "FY_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": False,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "r5ry4y",
            "product": {
                "UILogicId": "DS_3",
                "_id": "5ae197706b16800001c28b3f",
                "icon": "5b67c0c12abf710001721e8c",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/5b67c0c12abf710001721e8c",
                "materialNo": "702-0000-0215",
                "model": "DS43-PE",
                "name": "DS43",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": False
                }
            }
        },
        {
            "classid": "evk9d0",
            "product": {
                "UILogicId": "DS_3",
                "_id": "5bc6a2a3c35dbf0001f5403f",
                "icon": "5bc6d170997b2b0001502134",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/5bc6d170997b2b0001502134",
                "materialNo": "702-0000-0223",
                "model": "DH56-EW",
                "name": "DH56",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": False
                }
            }
        },
        {
            "classid": "rxw251",
            "product": {
                "UILogicId": "DU_3",
                "_id": "5c9ddbe8da94f10001962b54",
                "icon": "5ce50e6e463695000198c30d",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/5ce50e6e463695000198c30d",
                "materialNo": "130-6311-0201",
                "model": "DU31",
                "name": "DEEBOT N3 Fun",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "qqkn9n",
            "product": {
                "UILogicId": "DV_3",
                "_id": "5c233dabe9cd2d00013e5a45",
                "icon": "5d0ae3fba3ae3700019ec45e",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/5d0ae3fba3ae3700019ec45e",
                "materialNo": "110-1825-0006",
                "model": "DV35",
                "name": "DEEBOT N5 GO",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "nfkvme",
            "product": {
                "UILogicId": "DU_3",
                "_id": "5c9ddcb4e6ca94000108250d",
                "icon": "5ce5f043463695000198c31c",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/5ce5f043463695000198c31c",
                "materialNo": "130-6311-0203",
                "model": "DU33",
                "name": "DEEBOT N3 Neo",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "1zbh67",
            "product": {
                "UILogicId": "DX_93",
                "_id": "5ce66ecc463695000198c330",
                "icon": "606278a75730a00008e787cd",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/606278a75730a00008e787cd",
                "materialNo": "110-1816-0006",
                "model": "DX93S",
                "name": "DEEBOT T5 Power",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "a164vZP1b7c",
            "product": {
                "UILogicId": "DV_33_PS",
                "_id": "5e65fa2c5963740dac34693d",
                "icon": "606421b6d098070008381fc0",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/606421b6d098070008381fc0",
                "materialNo": "110-1920-0401",
                "model": "DJ65T_FEIYAN",
                "name": "DEEBOT N5S POWER",
                "ota": True,
                "smartType": "QRP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": False,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "6xlfc3",
            "product": {
                "UILogicId": "U2_HIGH",
                "_id": "5e9909e62fcf7beaa886019e",
                "icon": "6064222328c3b800084e4c05",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/6064222328c3b800084e4c05",
                "materialNo": "130-6225-0601",
                "model": "U2_L",
                "name": "DEEBOT U2",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": False
                }
            }
        },
        {
            "classid": "zxbbs8",
            "product": {
                "UILogicId": "DK_4",
                "_id": "5cf77f2576a6f00001b4751d",
                "icon": "5d3fe563566ff6000103ade2",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/5d3fe563566ff6000103ade2",
                "materialNo": "110-1901-0001",
                "model": "DK45",
                "name": "DEEBOT U3 Fun",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "qsfa4t",
            "product": {
                "UILogicId": "DK_4",
                "_id": "5d098d6b3e5613000104c3b4",
                "icon": "5d3fe5368f744f000192a1eb",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/5d3fe5368f744f000192a1eb",
                "materialNo": "110-1901-0003",
                "model": "DK41",
                "name": "DEEBOT U3 Go",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "bs40nz",
            "product": {
                "UILogicId": "DX_AI",
                "_id": "5de0d6658c8297000142b807",
                "icon": "604efc0df49feb0008d0c93e",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/604efc0df49feb0008d0c93e",
                "materialNo": "110-1913-0002",
                "model": "DXAI",
                "name": "DEEBOT T8 AIVI",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": False,
                    "tmjl": False
                }
            }
        },
        {
            "classid": "sef712",
            "product": {
                "UILogicId": "DK_4GLINE",
                "_id": "5e5e2970d11c1fe3a7bd777d",
                "icon": "5e5e2967d11c1f5ab7bd777b",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/5e5e2967d11c1f5ab7bd777b",
                "materialNo": "110-1901-0801",
                "model": "DK47",
                "name": "DEEBOT U3 LINE FRIENDS",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": True,
                    "assistant": True,
                    "share": True,
                    "tmjl": False
                }
            }
        },
        {
            "classid": "30o0rk",
            "product": {
                "UILogicId": "DX_3",
                "_id": "5d4b93c9566ff6000103afbc",
                "icon": "6062789d5730a00008e787cc",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/6062789d5730a00008e787cc",
                "materialNo": "110-1816-0007",
                "model": "DX35",
                "name": "DEEBOT T5 Pro",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "7cswgv",
            "product": {
                "UILogicId": "DV_33_P",
                "_id": "5e65f6fa596374dc97346934",
                "icon": "606421bdd098070008381fc1",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/606421bdd098070008381fc1",
                "materialNo": "110-1920-0002",
                "model": "DV35_S",
                "name": "DEEBOT N5S GO",
                "ota": True,
                "smartType": "QRP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "q5ez2q",
            "product": {
                "UILogicId": "DN_5",
                "_id": "5afb8d706b16800001c28b50",
                "icon": "5b303f68316e26000141a4ed",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/5b303f68316e26000141a4ed",
                "materialNo": "110-1810-0001",
                "model": "DN5",
                "name": "DN5系列",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "dqc0nv",
            "product": {
                "UILogicId": "DE_5G",
                "_id": "5b6567f3a8a1e00001f497fc",
                "icon": "5b6567f32abf710001721e8a",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/5b6567f32abf710001721e8a",
                "materialNo": "110-1711-0002",
                "model": "DE53",
                "name": "DE53",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": False
                }
            }
        },
        {
            "classid": "a1myR6pZui3",
            "product": {
                "UILogicId": "DX_5",
                "_id": "5c00e560ebcd570001d604a7",
                "icon": "6062785298318f000894a22d",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/6062785298318f000894a22d",
                "materialNo": "110-1819-0001",
                "model": "DX55-BS",
                "name": "DEEBOT T5 Neo",
                "ota": True,
                "smartType": "FY_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": False,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "c1uc25",
            "product": {
                "UILogicId": "DX_3",
                "_id": "5cd51a842721d200010152e8",
                "icon": "60627893ec974b0008d07599",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/60627893ec974b0008d07599",
                "materialNo": "110-1816-0005",
                "model": "DX32-PE",
                "name": "DEEBOT T5 Plus",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "a1AM9eIeoon",
            "product": {
                "UILogicId": "DJ_35S",
                "_id": "5dc1137ae1e94e0001365e8c",
                "icon": "60642353ec974b0008d0759c",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/60642353ec974b0008d0759c",
                "materialNo": "110-1713-0103",
                "model": "DJ35-WR",
                "name": "DJ35",
                "ota": True,
                "smartType": "QRP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": False,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "gnqx18",
            "product": {
                "UILogicId": "DV_33_P",
                "_id": "5e61ee3840a427aa4cb17e7d",
                "icon": "606421c57b05660008329a8e",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/606421c57b05660008329a8e",
                "materialNo": "110-1920-0001",
                "model": "DV33_S",
                "name": "DEEBOT N5S FUN",
                "ota": True,
                "smartType": "QRP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "i6n4j6",
            "product": {
                "UILogicId": "DV_5",
                "_id": "5c6a21d7e0bd76000156d208",
                "icon": "5d12e4c3a3ae3700019ec5e5",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/5d12e4c3a3ae3700019ec5e5",
                "materialNo": "110-1825-0004",
                "model": "DJ65",
                "name": "DEEBOT N5 POWER",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": False
                }
            }
        },
        {
            "classid": "8sl3p4",
            "product": {
                "UILogicId": "DN_58",
                "_id": "5c80ae91b3eef3000197f5d2",
                "icon": "5cbeb6e0587a610001cf2c55",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/5cbeb6e0587a610001cf2c55",
                "materialNo": "110-1903-0001",
                "model": "DN58",
                "name": "DN58",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "4ga86x",
            "product": {
                "UILogicId": "DK_4",
                "_id": "5d098da03e5613000104c3b7",
                "icon": "5d3fe5558f744f000192a1ec",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/5d3fe5558f744f000192a1ec",
                "materialNo": "110-1901-0002",
                "model": "DK43\t",
                "name": "DEEBOT U3 Neo",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": False
                }
            }
        },
        {
            "classid": "1pu7y1",
            "product": {
                "UILogicId": "U2_HIGH",
                "_id": "5e990a162fcf7b4fd08601a4",
                "icon": "6064222ff49feb0008d0ca24",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/6064222ff49feb0008d0ca24",
                "materialNo": "130-6225-0606",
                "model": "U2_M",
                "name": "DEEBOT U2 POWER",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": False
                }
            }
        },
        {
            "classid": "tuci8v",
            "product": {
                "UILogicId": "T5_SE",
                "_id": "5f08217e01edfa00085b299c",
                "icon": "60627a4bf5e4b60008973e78",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/60627a4bf5e4b60008973e78",
                "materialNo": "110-2009-0001",
                "model": "N8_LDS_WHITE",
                "name": "DEEBOT N8",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "c7t1fl",
            "product": {
                "UILogicId": "T5_SE",
                "_id": "5f0821b4821ecf0008ef8217",
                "icon": "60627a667874eb0008430b22",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/60627a667874eb0008430b22",
                "materialNo": "110-2009-0002",
                "model": "N8_LDS_PINK",
                "name": "DEEBOT N8",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "xz9k5z",
            "product": {
                "UILogicId": "T5_SE",
                "_id": "5f4766a5aa164000081c1d6a",
                "icon": "60627a5d590866000824d335",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/60627a5d590866000824d335",
                "materialNo": "110-2009-0701",
                "model": "N8_DTOF_WHITE",
                "name": "DEEBOT N8",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": False
                }
            }
        },
        {
            "classid": "uzbtlw",
            "product": {
                "UILogicId": "T5_SE",
                "_id": "5f4766da282c6300083c2eb4",
                "icon": "60627a6dd098070008381fbf",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/60627a6dd098070008381fbf",
                "materialNo": "110-2009-0702",
                "model": "N8_DTOF_PINK",
                "name": "DEEBOT N8",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": False
                }
            }
        },
        {
            "classid": "ffz0o8",
            "product": {
                "UILogicId": "DT_8SE",
                "_id": "5f55ce720a4f700008012fda",
                "icon": "60627a77e6e9af000874f02d",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/60627a77e6e9af000874f02d",
                "materialNo": "110-2008-0003",
                "model": "N8_PRO_JD",
                "name": "DEEBOT N8 PRO",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": False
                }
            }
        },
        {
            "classid": "6d4awg",
            "product": {
                "UILogicId": "DT_8SE",
                "_id": "5f55cec60a4f700008012fde",
                "icon": "60627a3dd098070008381fbe",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/60627a3dd098070008381fbe",
                "materialNo": "110-2008-0004",
                "model": "N8_PRO_TM",
                "name": "DEEBOT N8 PRO",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": False
                }
            }
        },
        {
            "classid": "bjkc7h",
            "product": {
                "UILogicId": "winbot",
                "_id": "5f7176b8266f2d000853e852",
                "icon": "6049b2b0e6e9af000874eeed",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/6049b2b0e6e9af000874eeed",
                "materialNo": "111-2005-0002",
                "model": "W920",
                "name": "WINBOT 920",
                "ota": True,
                "smartType": "BT",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": False,
                    "tmjl": False
                }
            }
        },
        {
            "classid": "a1Ox9bIdxeM",
            "product": {
                "UILogicId": "T9_PRO_A",
                "_id": "5f88127718316a000812c35f",
                "icon": "603f509a32b13b00092cdbed",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/603f509a32b13b00092cdbed",
                "materialNo": "110-2010-0101",
                "model": "T9_FEIYAN",
                "name": "DEEBOT T9 MAX",
                "ota": True,
                "smartType": "FY_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": False,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "dqcneu",
            "product": {
                "UILogicId": "T9_PRO",
                "_id": "5f8812bf18316a000812c363",
                "icon": "603f50928da56e0008ce7cb9",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/603f50928da56e0008ce7cb9",
                "materialNo": "110-2010-0001",
                "model": "T9_ECOVACS",
                "name": "DEEBOT T9 POWER",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "a7lhb1",
            "product": {
                "UILogicId": "DK_850_CN",
                "_id": "5f911e2fb789620008056fd2",
                "icon": "603f50064ec6fe0008f6c257",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/603f50064ec6fe0008f6c257",
                "materialNo": "130-6224-1301",
                "model": "N9_PLUS",
                "name": "DEEBOT N9+",
                "ota": True,
                "smartType": "QRP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "8kwdb4",
            "product": {
                "UILogicId": "T9_AF",
                "_id": "5f963160b789620008056feb",
                "icon": "603f50488da56e0008ce7cb7",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/603f50488da56e0008ce7cb7",
                "materialNo": "110-2011-0001",
                "model": "T9_AIVI_AF",
                "name": "DEEBOT T9 AIVI",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": False
                }
            }
        },
        {
            "classid": "1qw8wu",
            "product": {
                "UILogicId": "ANDY_PRO",
                "_id": "600a90710b769f000838bb1a",
                "icon": "6087ae7f28c3b800084e4ce3",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/6087ae7f28c3b800084e4ce3",
                "materialNo": "113-2033-0001",
                "model": "ANDY_PRO",
                "name": "ANDY PRO",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "r8pxwt",
            "product": {
                "UILogicId": "DK_850_CN_ALI",
                "_id": "6020e49b841a8d0008a60952",
                "icon": "603f50124ec6fe0008f6c258",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/603f50124ec6fe0008f6c258",
                "materialNo": "130-6231-1301",
                "model": "N9_PLUS_ALI",
                "name": "DEEBOT N9+智能语音版",
                "ota": True,
                "smartType": "QRP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "5467kl",
            "product": {
                "UILogicId": "DT_8SE",
                "_id": "6035b5ebbfe67c0009a1238e",
                "icon": "6035b5e99a664100088c7e71",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/6035b5e99a664100088c7e71",
                "materialNo": "110-2008-1201",
                "model": "N8_PRO_PLUS",
                "name": "DEEBOT N8 PRO+",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "kw9ayx",
            "product": {
                "UILogicId": "T9_AF",
                "_id": "605401fea606e100085d9f77",
                "icon": "606bbb72e6e9af000874f034",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/606bbb72e6e9af000874f034",
                "materialNo": "110-2011-0301",
                "model": "T9_AIVI_PLUS",
                "name": "DEEBOT T9 AIVI+",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "vn63ni",
            "product": {
                "UILogicId": "DT_8",
                "_id": "60643083d098070008381fc3",
                "icon": "6080c98128c3b800084e4c2b",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/6080c98128c3b800084e4c2b",
                "materialNo": "110-1921-0103",
                "model": "T8NEO",
                "name": "DEEBOT T8 NEO",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "a1zrIzTBxoD",
            "product": {
                "UILogicId": "T9_PRO_A",
                "_id": "6087d6aae6e9af000874f056",
                "icon": "6087d6a80edcb00009419a23",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/6087d6a80edcb00009419a23",
                "materialNo": "110-2010-0105",
                "model": "T9_FEIYAN_ECO",
                "name": "DEEBOT T9 MAX",
                "ota": True,
                "smartType": "FY_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": False,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "dj8zpr",
            "product": {
                "UILogicId": "T9_PRO",
                "_id": "6087d70a0edcb00009419a25",
                "icon": "6087d70898318f000894a259",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/6087d70898318f000894a259",
                "materialNo": "110-2010-0002",
                "model": "T9_ECOVACS_ECO",
                "name": "DEEBOT T9 POWER",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "1ikxdp",
            "product": {
                "UILogicId": "T10_CN_N_TURING",
                "_id": "60b8873f683f130008c65aab",
                "icon": "6144475902dccd0007986ed6",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/6144475902dccd0007986ed6",
                "materialNo": "110-2102-0101",
                "model": "DEX11",
                "name": "DEEBOT X1 TURBO",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "8bja83",
            "product": {
                "UILogicId": "T10_OMNI",
                "_id": "60b886a25312620009b03583",
                "icon": "6144472ae920dd0008eec9fc",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/6144472ae920dd0008eec9fc",
                "materialNo": "110-2102-0001",
                "model": "DEX11",
                "name": "DEEBOT X1 OMNI",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "2qzzvk",
            "product": {
                "UILogicId": "winbot",
                "_id": "60fa622ea099aa00081aeeb9",
                "icon": "60fa6214eef7ae00089181c7",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/60fa6214eef7ae00089181c7",
                "materialNo": "111-2005-0004",
                "model": "W920_CN_GD",
                "name": "WINBOT 920",
                "ota": True,
                "smartType": "BT",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": False,
                    "tmjl": False
                }
            }
        },
        {
            "classid": "w78x2w",
            "product": {
                "UILogicId": "bruce_cn_n_bruce",
                "_id": "612727c10bee60000811a79b",
                "icon": "61e767329a06ef0008260f24",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/61e767329a06ef0008260f24",
                "materialNo": "113-2109-0001",
                "model": "BRUCE",
                "name": "Z1",
                "ota": True,
                "smartType": "QRP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "ylgz95",
            "product": {
                "UILogicId": "at90_cn_h_at90",
                "_id": "61272e2e44552e0008ec377a",
                "icon": "61e767695d4d1700083b1980",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/61e767695d4d1700083b1980",
                "materialNo": "201-2109-0200",
                "model": "AT90",
                "name": "Z1检测仪",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "gw6osz",
            "product": {
                "UILogicId": "belugapro_cn_h_beluga",
                "_id": "6130735e02dccd0007986eb4",
                "icon": "6184e423e4ce7a000863fa5e",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/6184e423e4ce7a000863fa5e",
                "materialNo": "111-2112-0003",
                "model": "BELUGA_PRO_CN",
                "name": "WINBOT W1 PRO",
                "ota": True,
                "smartType": "BT",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": False,
                    "tmjl": False
                }
            }
        },
        {
            "classid": "xark5p",
            "product": {
                "UILogicId": "beluga_cn_h_beluga",
                "_id": "613079a3ce69500009783c13",
                "icon": "6184e41854a09f000853477f",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/6184e41854a09f000853477f",
                "materialNo": "111-2112-0201",
                "model": "BELUGA_CN",
                "name": "WINBOT W1",
                "ota": True,
                "smartType": "BT",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": False,
                    "tmjl": False
                }
            }
        },
        {
            "classid": "yaj7uz",
            "product": {
                "UILogicId": "t10_cn_n_curieacs",
                "_id": "6160026a7aed1a0009a245b8",
                "icon": "62341c52f073db0008706a25",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/62341c52f073db0008706a25",
                "materialNo": "110-2116-0001",
                "model": "CURIE_ACS",
                "name": "DEEBOT T10 TURBO",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "kk6yqh",
            "product": {
                "UILogicId": "t10_cn_n_curie",
                "_id": "61600241870ffa0008959a8b",
                "icon": "61e91357f51d910008955ea8",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/61e91357f51d910008955ea8",
                "materialNo": "110-2113-0001",
                "model": "CURIE",
                "name": "DEEBOT T10",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "gcn08m",
            "product": {
                "UILogicId": "t10_cn_n_newton",
                "_id": "6160021c35ec4500084a0aea",
                "icon": "61c4227cde3f010008c54cce",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/61c4227cde3f010008c54cce",
                "materialNo": "110-2115-0001",
                "model": "NEWTON",
                "name": "DEEBOT X1",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "dw6xbv",
            "product": {
                "UILogicId": "T10_OMNI",
                "_id": "619763f2d7921a0008b70c51",
                "icon": "61c589f9de3f010008c54ccf",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/61c589f9de3f010008c54ccf",
                "materialNo": "110-2102-0002",
                "model": "EINSTEIN_OFFICIAL",
                "name": "DEEBOT X1 OMNI",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "hxm494",
            "product": {
                "UILogicId": "t10_cn_n_curieomni",
                "_id": "623d59939df33a000847cbbf",
                "icon": "6254ec9c1c821300084bfdf8",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/6254ec9c1c821300084bfdf8",
                "materialNo": "110-2116-0301",
                "model": "CURIE_OMNI",
                "name": "DEEBOT T10 OMNI",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "vqesd1",
            "product": {
                "UILogicId": "t10_cn_n_curie",
                "_id": "628466644ba3ef0008357d14",
                "icon": "62846644fa39a5000801379f",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/62846644fa39a5000801379f",
                "materialNo": "110-2113-0003",
                "model": "CURIE_L",
                "name": "DEEBOT T10 ",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "m2sj78",
            "product": {
                "UILogicId": "t10_cn_n_curieacs",
                "_id": "628465dffa39a5000801379c",
                "icon": "628465d99475a40009ed9f03",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/628465d99475a40009ed9f03",
                "materialNo": "110-2116-0401",
                "model": "CURIE_ACS_L",
                "name": "DEEBOT T10 TURBO ",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "yi396x",
            "product": {
                "UILogicId": "t10_cn_n_curieomniaw",
                "_id": "62cd195d593a080008c2ccb4",
                "icon": "62cd195b14ff0a00089064a8",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/62cd195b14ff0a00089064a8",
                "materialNo": "110-2116-0501",
                "model": "CURIE_OMNI_AW",
                "name": "DEEBOT T10 OMNI",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "8onkgl",
            "product": {
                "UILogicId": "t10_cn_n_omniaw",
                "_id": "62cd18fd1cc30d00087713be",
                "icon": "62cd18f8f4e4fa0008303e32",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/62cd18f8f4e4fa0008303e32",
                "materialNo": "110-2102-1101",
                "model": "EINSTEIN_AW",
                "name": "DEEBOT X1 OMNI",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": True,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "s523z1",
            "product": {
                "UILogicId": "x1pro_cn_n_omni",
                "_id": "62cd1816b169120008a6dddc",
                "icon": "62f363f4286ccf0008309d20",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/62f363f4286ccf0008309d20",
                "materialNo": "110-2216-0001",
                "model": "EINSTEIN_PRO",
                "name": "DEEBOT X1 PRO OMNI",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "t01m2d",
            "product": {
                "UILogicId": "andyprocq_cn_h_andyprocq",
                "_id": "62cfda0af4e4fa0008303e36",
                "icon": "638800dfcac66e0008a6f9ce",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/638800dfcac66e0008a6f9ce",
                "materialNo": "113-2206-0101",
                "model": "ANDY_PRO_CQ",
                "name": "Andy Pro(甲醛数显版)",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "2c9j2h",
            "product": {
                "UILogicId": "avacq_cn_h_avacq",
                "_id": "62cfab8ab678eb00080d08dc",
                "icon": "63086277bc488600089a8217",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/63086277bc488600089a8217",
                "materialNo": "113-2206-0001",
                "model": "AVA_CQ",
                "name": "AVA PRO",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "o70fsg",
            "product": {
                "UILogicId": "t10_cn_n_curieacs",
                "_id": "630871a4fdb2d000081e56f2",
                "icon": "630871a2bebd0f0008cbcb07",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/630871a2bebd0f0008cbcb07",
                "materialNo": "110-2116-0403",
                "model": "CURIE_ACS_H",
                "name": "DEEBOT T10 TURBO 尊享版",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "hq6u2v",
            "product": {
                "UILogicId": "t10_cn_n_omniwhite",
                "_id": "6332ae1776d82500085b7133",
                "icon": "63412bdfe483360008c6fb7f",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/63412bdfe483360008c6fb7f",
                "materialNo": "110-2102-1103",
                "model": "EINSTEIN_AW_W",
                "name": "DEEBOT X1 OMNI",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "ej16u1",
            "product": {
                "UILogicId": "t10_cn_n_darwin",
                "_id": "63637ffee067df00081c395d",
                "icon": "640547e9f13a390008278e38",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/640547e9f13a390008278e38",
                "materialNo": "110-2230-0001",
                "model": "DARWIN_OMNI",
                "name": "DEEBOT T20 MAX",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "m4xnd8",
            "product": {
                "UILogicId": "t10_cn_n_darwinomni",
                "_id": "63638028dd24c00009dc9789",
                "icon": "640547f88b58f90008581a7d",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/640547f88b58f90008581a7d",
                "materialNo": "110-2242-0001",
                "model": "DARWIN_OMNI_ULTRA",
                "name": "DEEBOT T20 PRO",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "0x4diu",
            "product": {
                "UILogicId": "goat_cn_h_goat",
                "_id": "637ad66c844ca0000800e40a",
                "icon": "642fbde059c7210008165ed5",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/642fbde059c7210008165ed5",
                "materialNo": "116-2201-0101",
                "model": "GOAT",
                "name": "GOAT",
                "ota": True,
                "smartType": "BLAP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "0b1osc",
            "product": {
                "UILogicId": "at90_cn_h_at91",
                "_id": "637ad88ecac66e0008a6f9cb",
                "icon": "63887a08094449000825ba32",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/63887a08094449000825ba32",
                "materialNo": "201-2109-1200",
                "model": "AT90_CN_NEW",
                "name": "Z1检测仪",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "f6nueg",
            "product": {
                "UILogicId": "t10_cn_n_darwinlite",
                "_id": "63b69f510febc000084f0e0d",
                "icon": "642240911bef2900088e0f44",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/642240911bef2900088e0f44",
                "materialNo": "110-2231-0201",
                "model": "DARWIN_OMNI_LITE",
                "name": "DEEBOT T20",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "9mttj0",
            "product": {
                "UILogicId": "t10_cn_n_darwinomni_a",
                "_id": "63b69fad5f4d520008a88a62",
                "icon": "6405480d20fc9a0008a0f410",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/6405480d20fc9a0008a0f410",
                "materialNo": "110-2230-0401",
                "model": "DARWIN_OMNI_ULTRA_A",
                "name": "DEEBOT T20 MAX PLUS",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "paeygf",
            "product": {
                "UILogicId": "t10_cn_n_darwinomni_c",
                "_id": "63b69ff1a20a1f000891e46a",
                "icon": "640fca4ef000f9000830b3d9",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/640fca4ef000f9000830b3d9",
                "materialNo": "110-2242-0101",
                "model": "DARWIN_OMNI_ULTRA_C",
                "name": "DEEBOT T20 PRO PLUS",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "jyol34",
            "product": {
                "UILogicId": "belugapro_cn_h_beluga",
                "_id": "63bd1764893d260008b5b1cf",
                "icon": "63ef4e875e2e5f0008688e18",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/63ef4e875e2e5f0008688e18",
                "materialNo": "111-2112-0006",
                "model": "BELUGA_PRO_PLUS_CN",
                "name": "W1S PRO",
                "ota": True,
                "smartType": "BT",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "ji5ax5",
            "product": {
                "UILogicId": "beluga_cn_h_beluga",
                "_id": "63c647c3db3a6e0008dfb2d8",
                "icon": "64364790f6b6ef00082ce027",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/64364790f6b6ef00082ce027",
                "materialNo": "111-2252-0001",
                "model": "W930",
                "name": "WINBOT 960",
                "ota": True,
                "smartType": "BT",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "fhyic5",
            "product": {
                "UILogicId": "beluga_cn_h_beluga",
                "_id": "63c648132ff0fe00099ed1fa",
                "icon": "643647883fe1b50008b04ccf",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/643647883fe1b50008b04ccf",
                "materialNo": "111-2252-0101",
                "model": "W930_H",
                "name": "WINBOT 960",
                "ota": True,
                "smartType": "BT",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "a9fig5",
            "product": {
                "UILogicId": "x1pro_cn_n_omni",
                "_id": "63d784edc72fdb0008030c3f",
                "icon": "63ed92edf7088b0008eb943f",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/63ed92edf7088b0008eb943f",
                "materialNo": "110-2216-0101",
                "model": "EINSTEIN_PRO_H",
                "name": "DEEBOT X1 PRO OMNI至臻版",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "fwi6hv",
            "product": {
                "UILogicId": "t10_cn_n_darwinlite",
                "_id": "6438b4cf864c8300083d3dd2",
                "icon": "6447dbd83fe1b50008b04d9f",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/6447dbd83fe1b50008b04d9f",
                "materialNo": "110-2231-0202",
                "model": "DARWIN_OMNI_LITE_PDD",
                "name": "DEEBOT T10S OMNI",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "ik5fkn",
            "product": {
                "UILogicId": "x1pro_cn_n_omni_plusaw",
                "_id": "6448cea3f6b6ef00082ce032",
                "icon": "6448ce9cee50000009eade72",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/6448ce9cee50000009eade72",
                "materialNo": "110-2216-0301",
                "model": "X1_PRO_OMINI_HOT_PLUS",
                "name": "DEEBOT X1S PRO自动上下水套装",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        },
        {
            "classid": "t91wch",
            "product": {
                "UILogicId": "x1pro_cn_n_omni_plus",
                "_id": "6448ce2eae89b0000834e212",
                "icon": "6448ce281d53870008405543",
                "iconUrl": "https://portal.ecouser.net/api/pim/file/get/6448ce281d53870008405543",
                "materialNo": "110-2216-0201",
                "model": "X1_PRO_OMINI_HOT",
                "name": "DEEBOT X1S PRO",
                "ota": True,
                "smartType": "MQ_AP",
                "supportType": {
                    "alexa": False,
                    "assistant": False,
                    "share": True,
                    "tmjl": True
                }
            }
        }
]

RETURN_API_SUCCESS = "0000"
ERR_ACTIVATE_TOKEN_TIMEOUT = "1006"
ERR_COMMON = "0001"
ERR_DEFAULT = "9000"
ERR_EMAIL_NON_EXIST = "1002"
ERR_EMAIL_SEND_TIME_LIMIT = "1011"
ERR_EMAIL_USED = "1001"
ERR_INTERFACE_AUTH = "0002"
ERR_PARAM_INVALID = "0003"
ERR_PWD_WRONG = "1005"
ERR_RESET_PWD_TOKEN_TIMEOUT = "1007"
ERR_TIMESTAMP_INVALID = "0005"
ERR_TOKEN_INVALID = "0004"
ERR_USER_DISABLE = "1004"
ERR_USER_NOT_ACTIVATED = "1003"
ERR_WRONG_COMFIRM_PWD = "10010"
ERR_WRONG_EMAIL_ADDRESS = "1008"
ERR_WRONG_PWD_FROMATE = "1009"

API_ERRORS = {
    RETURN_API_SUCCESS: "0000",
    ERR_ACTIVATE_TOKEN_TIMEOUT: "1006",
    ERR_COMMON: "0001",
    ERR_DEFAULT: "9000",
    ERR_EMAIL_NON_EXIST: "1002",
    ERR_EMAIL_SEND_TIME_LIMIT: "1011",
    ERR_EMAIL_USED: "1001",
    ERR_INTERFACE_AUTH: "0002",
    ERR_PARAM_INVALID: "0003",
    ERR_PWD_WRONG: "1005",
    ERR_RESET_PWD_TOKEN_TIMEOUT: "1007",
    ERR_TIMESTAMP_INVALID: "0005",
    ERR_TOKEN_INVALID: "0004",
    ERR_USER_DISABLE: "1004",
    ERR_USER_NOT_ACTIVATED: "1003",
    ERR_WRONG_COMFIRM_PWD: "10010",
    ERR_WRONG_EMAIL_ADDRESS: "1008",
    ERR_WRONG_PWD_FROMATE: "1009",
}
