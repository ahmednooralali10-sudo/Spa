import asyncio
import json
import os
import random
import ssl
from threading import Thread
import time
from types import SimpleNamespace
import unicodedata
import uuid

import aiohttp
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from google.protobuf import descriptor as _descriptor
from google.protobuf import descriptor_pool as _descriptor_pool
from google.protobuf import runtime_version as _runtime_version
from google.protobuf import symbol_database as _symbol_database
from google.protobuf.internal import builder as _builder
from protobuf_decoder.protobuf_decoder import Parser
import requests
import urllib3

print = lambda *args, **kwargs: None


OB_VERSION = "OB56"
PAYLOAD_OB = "OB56"
DEFAULT_CLIENT_VER = "1.135.4"
CLIENT_VERSION = "1.135.4"
VERSION_CODE = "2019121489"
ONLINE_PORT = 39698
CHAT_PORT = 39800
AES_KEY = bytes([52, 62, 33, 63, 68, 77, 70, 42, 52, 85, 43, 58, 84, 36, 46, 52])
AES_IV = bytes([116, 114, 117, 49, 42, 101, 78, 33, 116, 73, 67, 46, 98, 125, 106, 126])
ME_REGIONS = ("ME", "MENA", "MIDDLE_EAST")
ACCOUNTS_FILE = "account.txt"
TARGETS_FILE = "targets.json"
LOGIN_URL = "https://loginbp.ppmainecoonghj.com"
CLIENT_URL = "https://clientbp.ppmainecoonghj.com"
START_JITTER_MIN = 0.5
START_JITTER_MAX = 1.2
STAGGER_MIN = 0.2
STAGGER_MAX = 0.6
LOGIN_RETRY_DELAY = 1.8
LOGIN_MAX_RETRIES = 4
GLD_MAX_RETRIES = 4
TCP_KEEPALIVE_SEC = 8
TCP_RECONNECT_LIMIT = 5
SESSION_LIFETIME = 5.5 * 3600
FIELD_57 = '7428b253defc164018c604a1ebbfebdf'
FIELD_74 = '/data/app/com.dts.freefireth-IvlePL3CBy1rVOMJGfd-wA==/lib/arm64'
FIELD_77 = '2005116b63d621a3d42d55a46afff998|/data/app/com.dts.freefireth-IvlePL3CBy1rVOMJGfd-wA==/base.apk'
FIELD_94 = 'KqsHT1m12gXw39I5SpFZOfGWIfwno/o4hdm7Qgn1vZRO4zhLN13TRgoFV4AtlhuyhQ+bnv1ZPTAM3duJuW/Vr5nlK7U='
FIELD_102_HEX = '44061141540d0b064d565d140d054d0a13670c025d040f74040a7750535f6f5c5037'
FIELD_106 = 'https://dl.gmc.freefiremobile.com/live/ABHotUpdates/|https://core-gmc.freefiremobile.com/live/ABHotUpdates/|6a424c8e961f5b2ca2bb70259b5a2685'
FIELD_107 = '1.4e21d38902f781fc'
FIELD_108_HEX = '47475245010101007a0200005a697027fc7c7c202441e293ae463c8843fb71ed4317fbabaa59bd2f1b239062840cd65c480953e7cb033b3469c984f2b468ae134abd6483fc90b01b81fecb3af8919ca637bf1a9fbd3b110c6857015148a1f3a6d6b2b382672ddf81b5a597c9929aff398aa1dcb2071b8aa0cde41d38198eb27991865de9b701b213008d8c413f09bb8352f2e483a74920edafd1a033cc32b4d24fc26400049542462526d6afb60772c05ec1c812f6a89b48e098f023d437fff9253538a06c103eafe86450a6af08ab7171eb9115eda98376d2815f3bf32f7c8813c907fd9c5671aa340d1f2f1186eabdf799baf18ee19dd2b94cfccac70b523e28611024a99b1b32e04ae55594819cde04b69a59ff03692bac374bd433cc4a57fb216c45cd4768f45f9d73acb0eab8dd346d440d8f7717d1c7b25bc012b9faaf6f53a524085346a52591c2d635a2045aabdf91125b57034d57f092796e40725743bb17f883af42c55a1b026733f40e3ef4d1c02f3d714990e071fa9d6482ed3370debf1abd4da1a2d01ae75eee5419b2323e13da1f6ba5ccfbf970005aacf95383a64faad2bd98bf73c472e9e180579e89b31bfe4cd8b073908c7e9a15b861ffd7b5d1c6dc181b17d4bb5c8f0c278ee08e499c21a526ed1b21b01722add0be62012046c719712d77fcc20766faca2987243c04367c8aa393f80294a5e013f8b2264466c20d80620a0d97da1636c20dde192d46aec660c1902a98517f3c05d8e0672434cee8986bfd111c5ff096953f2f4713b30118b89ad3322aff05875725fd298ad77dfb17f90b6f424d5ccac2bfa6ff07ba5fad2151d5572166b383cf55e65edb0266022537d8c919d311fcb1daf5a0e3e25167f573496f7172f4bc17af5084e3910c632ff856458797d0f843968b8a2c296252bf391adbe4f8bd00f9b69abbdc439ef99c4171bb1337bf0873'


def ga_sv():

    return str(int(time.time()))


def base_headers():

    return {
        'User-Agent': 'UnityPlayer/2018.4.12f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)',
        'Connection': 'close',
        'Accept-Encoding': 'gzip',
        'Content-Type': 'application/x-www-form-urlencoded',
        'X-Unity-Version': '2018.4.12f1',
        'X-GA-SV': ga_sv(),
        'X-GA': 'v1 1',
        'ReleaseVersion': OB_VERSION,
    }

BASE_HEADERS = base_headers()


Hr = {
    'User-Agent': "Dalvik/2.1.0 (Linux; U; Android 11; ASUS_Z01QD Build/PI)",
    'Connection': "Keep-Alive",
    'Accept-Encoding': "gzip",
    'Content-Type': "application/x-www-form-urlencoded",
    'Expect': "100-continue",
    'X-Unity-Version': "2018.4.11f1",
    'X-GA': "v1 1",
    'X-GA-SV': ga_sv(),
    'ReleaseVersion': OB_VERSION}

def refresh_headers(headers=None):
    target = Hr if headers is None else headers
    target['ReleaseVersion'] = OB_VERSION
    target['X-GA-SV'] = ga_sv()
    return target


class BotState:
    def __init__(self):
        self.online_writer = None
        self.whisper_writer = None
        self.bot_uid = None
        self.ToKen = None
        self.region = None
        self.key = None
        self.iv = None
        self.loop = None


state = BotState()


_runtime_version.ValidateProtobufRuntimeVersion(
    _runtime_version.Domain.PUBLIC,
    6,
    30,
    0,
    '',
    'DecodeWhisperMsg.proto'
)


_sym_db = _symbol_database.Default()


DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(b'\n\x16\x44\x65\x63odeWhisperMsg.proto\"\xa8\x02\n\rDecodeWhisper\x12$\n\x04\x44\x61ta\x18\x05 \x01(\x0b\x32\x16.DecodeWhisper.Nested1\x1a\xf0\x01\n\x07Nested1\x12\x0b\n\x03uid\x18\x01 \x01(\x04\x12\x0f\n\x07\x43hat_ID\x18\x02 \x01(\x04\x12\x11\n\tchat_type\x18\x03 \x01(\x05\x12\x0b\n\x03msg\x18\x04 \x01(\t\x12/\n\x07\x44\x65tails\x18\t \x01(\x0b\x32\x1e.DecodeWhisper.Nested1.Nested2\x12\x35\n\rPlatform_Info\x18\r \x01(\x0b\x32\x1e.DecodeWhisper.Nested1.Nested3\x1a\x1b\n\x07Nested2\x12\x10\n\x08Nickname\x18\x01 \x01(\t\x1a\"\n\x07Nested3\x12\x17\n\x0fprofile_pic_url\x18\x01 \x01(\tb\x06proto3')

_globals = {}
_builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, _globals)
_builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, 'DecodeWhisperMsg_pb2', _globals)
if not _descriptor._USE_C_DESCRIPTORS:
  DESCRIPTOR._loaded_options = None
  _globals['_DECODEWHISPER']._serialized_start=27
  _globals['_DECODEWHISPER']._serialized_end=323
  _globals['_DECODEWHISPER_NESTED1']._serialized_start=83
  _globals['_DECODEWHISPER_NESTED1']._serialized_end=323
  _globals['_DECODEWHISPER_NESTED1_NESTED2']._serialized_start=260
  _globals['_DECODEWHISPER_NESTED1_NESTED2']._serialized_end=287
  _globals['_DECODEWHISPER_NESTED1_NESTED3']._serialized_start=289
  _globals['_DECODEWHISPER_NESTED1_NESTED3']._serialized_end=323
DEcwHisPErMsG_pb2 = SimpleNamespace(**_globals)


_runtime_version.ValidateProtobufRuntimeVersion(
    _runtime_version.Domain.PUBLIC,
    6,
    30,
    0,
    '',
    'MajorLoginRes.proto'
)


_sym_db = _symbol_database.Default()


DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(b'\n\x13MajorLoginRes.proto\"|\n\rMajorLoginRes\x12\x13\n\x0b\x61\x63\x63ount_uid\x18\x01 \x01(\x04\x12\x0e\n\x06region\x18\x02 \x01(\t\x12\r\n\x05token\x18\x08 \x01(\t\x12\x0b\n\x03url\x18\n \x01(\t\x12\x11\n\ttimestamp\x18\x15 \x01(\x03\x12\x0b\n\x03key\x18\x16 \x01(\x0c\x12\n\n\x02iv\x18\x17 \x01(\x0c\x62\x06proto3')

_globals = {}
_builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, _globals)
_builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, 'MajorLoginRes_pb2', _globals)
if not _descriptor._USE_C_DESCRIPTORS:
  DESCRIPTOR._loaded_options = None
  _globals['_MAJORLOGINRES']._serialized_start=23
  _globals['_MAJORLOGINRES']._serialized_end=147
MajoRLoGinrEs_pb2 = SimpleNamespace(**_globals)


_runtime_version.ValidateProtobufRuntimeVersion(
    _runtime_version.Domain.PUBLIC,
    6,
    30,
    0,
    '',
    'GetLoginDataRes.proto'
)


_sym_db = _symbol_database.Default()


DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(b'\n\x15GetLoginDataRes.proto\"\xa4\x01\n\x0cGetLoginData\x12\x12\n\nAccountUID\x18\x01 \x01(\x04\x12\x0e\n\x06Region\x18\x03 \x01(\t\x12\x13\n\x0b\x41\x63\x63ountName\x18\x04 \x01(\t\x12\x16\n\x0eOnline_IP_Port\x18\x0e \x01(\t\x12\x0f\n\x07\x43lan_ID\x18\x14 \x01(\x03\x12\x16\n\x0e\x41\x63\x63ountIP_Port\x18  \x01(\t\x12\x1a\n\x12\x43lan_Compiled_Data\x18\x37 \x01(\tb\x06proto3')

_globals = {}
_builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, _globals)
_builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, 'GetLoginDataRes_pb2', _globals)
if not _descriptor._USE_C_DESCRIPTORS:
  DESCRIPTOR._loaded_options = None
  _globals['_GETLOGINDATA']._serialized_start=26
  _globals['_GETLOGINDATA']._serialized_end=190
PorTs_pb2 = SimpleNamespace(**_globals)


_runtime_version.ValidateProtobufRuntimeVersion(
    _runtime_version.Domain.PUBLIC,
    6,
    30,
    0,
    '',
    'recieved_chat.proto'
)


_sym_db = _symbol_database.Default()


DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(b'\n\x13recieved_chat.proto\"\x80\x01\n\rrecieved_chat\x12\x13\n\x0bpacket_type\x18\x04 \x01(\x03\x12&\n\x07\x64\x65tails\x18\x05 \x01(\x0b\x32\x15.recieved_chat.nested\x1a\x32\n\x06nested\x12\x12\n\nplayer_uid\x18\x01 \x01(\x03\x12\x14\n\x0cteam_session\x18\x0e \x01(\tb\x06proto3')

_globals = {}
_builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, _globals)
_builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, 'recieved_chat_pb2', _globals)
if not _descriptor._USE_C_DESCRIPTORS:
  DESCRIPTOR._loaded_options = None
  _globals['_RECIEVED_CHAT']._serialized_start=24
  _globals['_RECIEVED_CHAT']._serialized_end=152
  _globals['_RECIEVED_CHAT_NESTED']._serialized_start=102
  _globals['_RECIEVED_CHAT_NESTED']._serialized_end=152
sQ_pb2 = SimpleNamespace(**_globals)


del DESCRIPTOR, _globals, _sym_db


def _pb_varint(n):
    out = bytearray()
    while True:
        b = n & 0x7F
        n >>= 7
        if n:
            b |= 0x80
        out.append(b)
        if not n:
            break
    return bytes(out)

def _pb_tag(f, wt):
    return _pb_varint((f << 3) | wt)

def _pb_str_field(f, v):
    d = v.encode("utf-8") if isinstance(v, str) else bytes(v)
    return _pb_tag(f, 2) + _pb_varint(len(d)) + d

def _pb_int_field(f, v):
    return _pb_tag(f, 0) + _pb_varint(int(v))

def _pb_msg_field(f, in_):
    return _pb_tag(f, 2) + _pb_varint(len(in_)) + in_


async def aes_encrypt(payload: bytes, key: bytes, iv: bytes) -> bytes:
    return AES.new(key, AES.MODE_CBC, iv).encrypt(pad(payload, AES.block_size))

def aes_encrypt_sync(payload: bytes, key: bytes, iv: bytes) -> bytes:
    return AES.new(key, AES.MODE_CBC, iv).encrypt(pad(payload, AES.block_size))

def encrypt_packet(plain_text):
    plain_text = bytes.fromhex(plain_text)
    key = AES_KEY
    iv = AES_IV
    cipher = AES.new(key, AES.MODE_CBC, iv)
    cipher_text = cipher.encrypt(pad(plain_text, AES.block_size))
    return cipher_text.hex()

def decrypt_packet(packet):
    packet = bytes.fromhex(packet)
    key = AES_KEY
    iv = AES_IV
    cipher = AES.new(key, AES.MODE_CBC, iv)
    plain_text = unpad(cipher.decrypt(packet), AES.block_size)
    return plain_text.hex()

def decrypt_api(cipher_text):
    key = AES_KEY
    iv = AES_IV
    cipher = AES.new(key, AES.MODE_CBC, iv)
    plain_text = unpad(cipher.decrypt(bytes.fromhex(cipher_text)), AES.block_size)
    return plain_text.hex()

def encrypt_api(plain_text):
    plain_text = bytes.fromhex(plain_text)
    key = AES_KEY
    iv = AES_IV
    cipher = AES.new(key, AES.MODE_CBC, iv)
    cipher_text = cipher.encrypt(pad(plain_text, AES.block_size))
    return cipher_text.hex()


async def EnC_Uid(H , Tp):
    e , H = [] , int(H)
    while H:
        e.append((H & 0x7F) | (0x80 if H > 0x7F else 0)) ; H >>= 7
    return bytes(e).hex() if Tp == 'Uid' else None

async def EnC_Vr(N):
    if N < 0: ''
    H = []
    while True:
        xAyOuBVal = N & 0x7F ; N >>= 7
        if N: xAyOuBVal |= 0x80
        H.append(xAyOuBVal)
        if not N: break
    return bytes(H)

def DEc_Uid(H):
    n = s = 0
    for b in bytes.fromhex(H):
        n |= (b & 0x7F) << s
        if not b & 0x80: break
        s += 7
    return n


async def CrEaTe_VarianT(field_number, value):
    field_header = (field_number << 3) | 0
    return await EnC_Vr(field_header) + await EnC_Vr(value)

async def CrEaTe_LenGTh(field_number, value):
    field_header = (field_number << 3) | 2
    encoded_value = value.encode() if isinstance(value, str) else value
    return await EnC_Vr(field_header) + await EnC_Vr(len(encoded_value)) + encoded_value

async def CrEaTe_ProTo(fields):
    packet = bytearray()
    for field, value in fields.items():
        if isinstance(value, dict):
            nested_packet = await CrEaTe_ProTo(value)
            packet.extend(await CrEaTe_LenGTh(field, nested_packet))
        elif isinstance(value, int):
            packet.extend(await CrEaTe_VarianT(field, value))
        elif isinstance(value, str) or isinstance(value, bytes):
            packet.extend(await CrEaTe_LenGTh(field, value))
    return packet


urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

async def DecodE_HeX(H):
    R = hex(H)
    F = str(R)[2:]
    if len(F) == 1: F = "0" + F ; return F
    else: return F

async def Fix_PackEt(parsed_results):
    result_dict = {}
    for result in parsed_results:
        field_data = {}
        field_data['wire_type'] = result.wire_type
        if result.wire_type == "varint":
            field_data['data'] = result.data
        if result.wire_type == "string":
            field_data['data'] = result.data
        if result.wire_type == "bytes":
            field_data['data'] = result.data
        elif result.wire_type == 'length_delimited':
            field_data["data"] = await Fix_PackEt(result.data.results)
        result_dict[result.field] = field_data
    return result_dict

async def DeCode_PackEt(input_text):
    try:
        parsed_results = Parser().parse(input_text)
        parsed_results_objects = parsed_results
        parsed_results_dict = await Fix_PackEt(parsed_results_objects)
        json_data = json.dumps(parsed_results_dict)
        return json_data
    except Exception as e:
        print(f"error {e}")
        return None


Iv = AES_IV
Key = AES_KEY

async def EnC_AEs(HeX):
    cipher = AES.new(Key , AES.MODE_CBC , Iv)
    return cipher.encrypt(pad(bytes.fromhex(HeX), AES.block_size)).hex()

async def DEc_AEs(HeX):
    cipher = AES.new(Key , AES.MODE_CBC , Iv)
    return unpad(cipher.decrypt(bytes.fromhex(HeX)), AES.block_size).hex()

async def EnC_PacKeT(HeX , K , V):
    return AES.new(K , AES.MODE_CBC , V).encrypt(pad(bytes.fromhex(HeX) ,16)).hex()

async def DEc_PacKeT(HeX , K , V):
    return unpad(AES.new(K , AES.MODE_CBC , V).decrypt(bytes.fromhex(HeX)) , 16).hex()


async def GeneRaTePk(Pk , N , K , V):
    PkEnc = await EnC_PacKeT(Pk , K , V)
    _ = await DecodE_HeX(int(len(PkEnc) // 2))
    if len(_) == 2: HeadEr = N + "000000"
    elif len(_) == 3: HeadEr = N + "00000"
    elif len(_) == 4: HeadEr = N + "0000"
    elif len(_) == 5: HeadEr = N + "000"
    else: print('ErroR => GeneRatinG ThE PacKeT !! ')
    return bytes.fromhex(HeadEr + _ + PkEnc)


async def xBunnEr():
    bN = [902000126 , 902000154 , 902000003 , 902027018 , 902027027 , 902039014 , 902040027 , 902042011 , 902048021 , 902048018 , 902000027 , 902000078 , 902000013 , 902000093 , 902000100 , 902000117 , 902000111 , 902000151 , 902000207 , 902000203 , 902027016 , 902027018 , 902033016 , 902027018 , 902027018 , 902027018 , 902027018 , 902027018 , 902027018]
    return random.choice(bN)


async def Ua():
    versions = [
        '4.0.18P6', '4.0.19P7', '4.0.20P1', '4.1.0P3', '4.1.5P2', '4.2.1P8',
        '4.2.3P1', '5.0.1B2', '5.0.2P4', '5.1.0P1', '5.2.0B1', '5.2.5P3',
        '5.3.0B1', '5.3.2P2', '5.4.0P1', '5.4.3B2', '5.5.0P1', '5.5.2P3'
    ]
    models = [
        'SM-A125F', 'SM-A225F', 'SM-A325M', 'SM-A515F', 'SM-A725F', 'SM-M215F', 'SM-M325FV',
        'Redmi 9A', 'Redmi 9C', 'POCO M3', 'POCO M4 Pro', 'RMX2185', 'RMX3085',
        'moto g(9) play', 'CPH2239', 'V2027', 'OnePlus Nord', 'ASUS_Z01QD',
    ]
    android_versions = ['9', '10', '11', '12', '13', '14']
    languages = ['en-US', 'es-MX', 'pt-BR', 'id-ID', 'ru-RU', 'hi-IN']
    countries = ['USA', 'MEX', 'BRA', 'IDN', 'RUS', 'VN']
    version = random.choice(versions)
    model = random.choice(models)
    android = random.choice(android_versions)
    lang = random.choice(languages)
    country = random.choice(countries)
    return f"GarenaMSDK/{version}({model};Android {android};{lang};{country};)"


async def xSEndMsg(Msg , Tp , Tp2 , id , K , V):
    feilds = {1: id , 2: Tp2 , 3: Tp, 4: Msg, 5: 1735129800, 7: 2, 9: {1: "xAyOuB", 2: int(await xBunnEr()), 3: 901048018, 4: 330, 5: 909034009, 8: "xAyOuB", 10: 1, 11: 1, 13: {1: 2}, 14: {1: 12484827014, 2: 8, 3: "\u0010\u0015\b\n\u000b\u0013\f\u000f\u0011\u0004\u0007\u0002\u0003\r\u000e\u0012\u0001\u0005\u0006"}, 12: 0}, 10: "en", 13: {3: 1}}
    Pk = (await CrEaTe_ProTo(feilds)).hex()
    Pk = "080112" + await EnC_Uid(len(Pk) // 2, Tp='Uid') + Pk
    return await GeneRaTePk(Pk, '1201', K, V)

async def xSEndMsgsQ(Msg , id , K , V):
    fields = {1: id , 2: id , 4: Msg , 5: 1756580149, 7: 2, 8: 904990072, 9: {1: "xAyOuB", 2: await xBunnEr(), 4: 330, 5: 827001005, 8: "xAyOuB", 10: 1, 11: 1, 13: {1: 2}, 14: {1: 1158053040, 2: 8, 3: "\u0010\u0015\b\n\u000b\u0015\f\u000f\u0011\u0004\u0007\u0002\u0003\r\u000e\u0012\u0001\u0005\u0006"}}, 10: "en", 13: {2: 2, 3: 1}}
    Pk = (await CrEaTe_ProTo(fields)).hex()
    Pk = "080112" + await EnC_Uid(len(Pk) // 2, Tp='Uid') + Pk
    return await GeneRaTePk(Pk, '1201', K, V)

async def AutH_Chat(T , uid, code , K, V):
    fields = {
  1: T,
  2: {
    1: uid,
    3: "en",
    4: str(code)
  }
}
    return await GeneRaTePk((await CrEaTe_ProTo(fields)).hex() , '1215' , K , V)

async def Msg_Sq(msg, owner, bot, K, V):
    fields = {
    1: 1,
    2: 2,
    2: {
        1: bot,
        2: owner,
        4: msg,
        5: 1757799182,
        7: 2,
        9: {
            1: "xAyOuB",
            2: await xBunnEr(),
            3: 909000024,
            4: 330,
            5: 909000024,
            7: 2,
            10: 1,
            11: 1,
            12: 0,
            13: {1: 2},
            14: {
                1: bot,
                2: 8,
                3: "\u0010\u0015\b\n\u000b\u0013\f\u000f\u0011\u0004\u0007\u0002\u0003\r\u000e\u0012\u0001\u0005\u0006"
            }
        },
        10: "ar",
        13: {3: 1},
        14: ""
    }
}
    proto_bytes = await CrEaTe_ProTo(fields)
    return await GeneRaTePk(proto_bytes.hex(), '1215', K, V)


async def AuthClan(CLan_Uid, AuTh, K, V):
    fields = {1: 3, 2: {1: int(CLan_Uid), 2: 1, 4: str(AuTh)}}
    return await GeneRaTePk((await CrEaTe_ProTo(fields)).hex() , '1201' , K , V)

async def AutH_GlobAl(K, V):
    fields = {
    1: 3,
    2: {
        2: 5,
        3: "en"
    }
    }
    return await GeneRaTePk((await CrEaTe_ProTo(fields)).hex() , '1215' , K , V)


async def GeTSQDaTa(D):
    uid = D['5']['data']['1']['data']
    chat_code = D["5"]["data"]["17"]["data"]
    squad_code = D["5"]["data"]["31"]["data"]
    return uid, chat_code , squad_code


async def ExiT(idT , K , V):
    fields = {
        1: 7,
        2: {
            1: idT,
        }
        }
    return await GeneRaTePk((await CrEaTe_ProTo(fields)).hex() , '0515' , K , V)


async def SendInvite(target_uid, K, V, region):
    fields = {
        1: 2,
        2: {
            1: int(target_uid),
            2: 'ME',
            4: 1
        }
    }
    if region.lower() == "ind":
        packet = '0514'
    elif region.lower() == "bd":
        packet = "0519"
    else:
        packet = "0515"
    return await GeneRaTePk((await CrEaTe_ProTo(fields)).hex(), packet, K, V)


async def FS(K,V,region):
    fields = {
            1: 9,
            2: {
                1: 13256361202
            }
            }
    if region.lower() == "ind":
        packet = '0514'
    elif region.lower() == "bd":
        packet = "0519"
    else:
        packet = "0515"
    return await GeneRaTePk((await CrEaTe_ProTo(fields)).hex() , packet , K , V)

async def CreateNewSquad(K, V, region):
    fields = {
        1: 1,
        2: {
            2: '011d',
            3: 1,
            4: 3,
            5: 'ar',
            8: {
                1: 'xAyOuB',
                2: 145,
                3: 'ME'
            },
            9: 1,
            10: '01030407090a0b12191a201d2729',
            11: 1,
            13: 1,
            14: {
                1: {
                    6: 56
                },
                2: 731,
                3: '745d59541601024c01015f02020d0905030304570608570d57060d53540402025f5707545301060613050645775945454c18021c051e1a0306491a4760785c53477d735a53486073421b5d5841075642426f5c63610914084e1f005e721f6001467e0c51634263771f5f554642434556660104040f13050445636e74634379505365047256665e405459657766510f615a5250420d11084858416a0d7a470c720065655c5f5a0370584559584a457f43675f460c16024e477a4258430c6050417a45545c47786456597a7a7163545907714109160849667377607d0b4a07657c5c45045f5d784f5b5665096464065875620411050d4d7f7444766661406a6205545d5b5f74507e0b0b535c67580877607d0a1a0148761e795678487f7871465874697177534971666d5a7574677075550d17034503781a675e60787f4d406d7a625d57797d441b47057b026d1a685a0d1102044b0d60040d706067756547767d66777b7f46007346667e43065e5c780813074c5606764057727546596364037054674d590161467f73416209077108',
                4: 'w]ZP',
                6: 11,
                7: '140b7d71715b751011',
                8: '1.135.4',
                9: 3,
                10: 2,
                11: '0362625351363559382b505637416456324b796f566c6364724541566d46795954394b384445494d7a4b646d4b4231562f2b5a727577754a307847426c36712b38683863796b56447967524f4e3676493259347a646974684371364b73464d33724e534a4c4274594f3256565a5465786235484c324c39544a7652514c55374a525663696154544d46776e594e4b4c35353150336c5831475150635668615a77396251674b4d30395a4b6a2f4d675a38656d66757a6e4b356f5a6734367841626a7761363273366235636469637867386a6d4e4944594c383638686e756c3044316a4e445636444a4a69614758456154782b5450696c6f69476f58333638497234563266697a63783934436f5562735039765855683438356a626233356a717a5577504365554c55776374534574456d68426c3957453943524873422b76504a39704863323479517a70446c74644779536f6a6a4f573166433343413733374e617255546d734a70355431686b35635853307134557a6f7a6b75684b6d42423067354f4563634b627a68506c585943712f666a59767531624174504d766437486f4e6e39696e53767679796c6156386e315837636b7978384575626b5868414734565069425961556a75667a2b75675a474164356872324c3156615434613143485745702f6b446142364849434b756f705770706c703151373265463252744f62544957487775305a6753474659514266396f6e48744e7a5035336e72457072366f6c5349455354393839414f494858313471384d4a5763546d514267486d6c3456454c617354426d6f2b36764149525752783664617256692f345147566f4c785944593359477a366e513d3d'
            },
            19: 329,
            21: '374f5219',
            24: {
                1: 21
            }
        }
    }
    if region.lower() == "ind":
        packet = '0514'
    elif region.lower() == "bd":
        packet = "0519"
    else:
        packet = "0515"
    return await GeneRaTePk((await CrEaTe_ProTo(fields)).hex(), packet, K, V)

async def ChangeSquadTo5(uid, K, V, region):
    fields = {
        1: 17,
        2: {
            1: int(uid),
            2: 1,
            3: 4,
            4: 1,
            5: '011d',
            8: 1
        }
    }
    if region.lower() == "ind":
        packet = '0514'
    elif region.lower() == "bd":
        packet = "0519"
    else:
        packet = "0515"
    return await GeneRaTePk((await CrEaTe_ProTo(fields)).hex(), packet, K, V)


async def OpEnSq(K, V, region):
    return await CreateNewSquad(K, V, region)

async def cHSq(Nu, Uid, K, V, region):
    return await ChangeSquadTo5(Uid, K, V, region)

async def SEnd_InV(Nu, Uid, K, V, region):
    return await SendInvite(Uid, K, V, region)


def get_device_for_account(account_identifier: str) -> dict:

    return {
        "unique_device_id": f"Google|{str(uuid.uuid4())}",
        "brand": "Samsung",
        "model": "SM-N9860",
        "gpu_renderer": "Adreno (TM) 750",
        "system_software": "Android OS 14 / API-34 (UQ1A.240205.08180011/lyb.20260818.001116)",
        "screen_width": 1600,
        "screen_height": 900,
        "screen_dpi": "240",
        "memory": 5944,
        "processor_details": "x86-64 SSE3 SSE4.1 SSE4.2 AVX | 2865 | 6",
        "client_ip": f"{random.randint(103, 223)}.{random.randint(10, 250)}.{random.randint(10, 250)}.{random.randint(10, 250)}",
    }


async def build_majorlogin_payload(open_id, access_token, platform, client_version, device_info, gld=False):

    f = {3: time.strftime('%Y-%m-%d %H:%M:%S'), 4: 'free fire', 5: int(platform), 7: client_version, 8: 'Android OS 9 / API-28 (PQ3A.190605.09022056/3793265)', 9: 'Handheld', 10: 'Verizon', 11: 'WIFI', 12: 1280, 13: 720, 14: '240', 15: 'x86-64 SSE3 SSE4.1 SSE4.2 AVX | 2865 | 4', 16: 7971, 17: 'Adreno (TM) 750', 18: 'OpenGL ES 3.1 v1', 19: (device_info or {}).get('unique_device_id') or f'Google|{uuid.uuid4()}', 20: (device_info or {}).get('client_ip') or f'{random.randint(103, 223)}.{random.randint(10, 250)}.{random.randint(10, 250)}.{random.randint(10, 250)}', 21: 'en', 22: open_id, 23: '4', 24: 'Handheld', 25: 'Xiaomi 2210132C', 26: 'ME', 29: access_token, 30: 1, 41: 'Verizon', 42: 'WIFI', 57: FIELD_57, 60: 52692, 61: 47181, 62: 2519, 63: 726, 64: 24041, 65: 28234, 66: 49505, 67: 52692, 73: 2, 74: FIELD_74, 76: 1, 77: FIELD_77, 78: 3, 79: 2, 81: '64', 83: '2019121489', 85: 3, 86: 'OpenGLES2', 87: 4095, 88: 4, 92: 9889, 93: 'android', 94: FIELD_94, 95: 51111207, 96: '{"cur_rate":null,"support_etc2":false}', 97: 1, 99: '0' if gld else '4', 100: '4', 102: bytes.fromhex(FIELD_102_HEX), 104: 16793, 105: 1, 106: FIELD_106, 107: FIELD_107, 108: bytes.fromhex(FIELD_108_HEX)}
    if gld:

        f[90] = 'Cairo'
        f[91] = 'C'
        f[103] = 1
    p = bytearray()
    for field, value in f.items():

        if isinstance(value, int):

            p += _pb_int_field(field, value)
        else:

            p += _pb_str_field(field, value)
    return await aes_encrypt(bytes(p), AES_KEY, AES_IV)

async def build_getlogindata_payload(open_id, access_token, platform, client_version, device_info):

    return await build_majorlogin_payload(open_id, access_token, platform, client_version, device_info, gld=True)


async def EncRypTMajoRLoGin(open_id, access_token, platform_id):
    device_info = get_device_for_account(open_id)
    return await build_majorlogin_payload(open_id, access_token, platform_id, CLIENT_VERSION, device_info)

async def EncRypTGetLoginData(open_id, access_token, platform_id):
    device_info = get_device_for_account(open_id)
    return await build_getlogindata_payload(open_id, access_token, platform_id, CLIENT_VERSION, device_info)


async def DecRypTMajoRLoGin(response):
    for offset in range(min(150, len(response))):
        try:
            proto = MajoRLoGinrEs_pb2.MajorLoginRes()
            proto.ParseFromString(response[offset:])
            if proto.account_uid > 0 and proto.token:
                return proto
        except Exception:
            continue
    raise ValueError('MajorLogin response parse failed')

async def DecRypTLoGinDaTa(data):
    for offset in range(min(150, len(data))):
        try:
            proto = PorTs_pb2.GetLoginData()
            proto.ParseFromString(data[offset:])
            if proto.Online_IP_Port and ':' in proto.Online_IP_Port:
                return proto
        except Exception:
            continue
    raise ValueError('GetLoginData response parse failed')


async def GeNeRaTeAccEss(uid, password):
    url = "https://100067.connect.garena.com/oauth/guest/token/grant"
    headers = {
        "Host": "100067.connect.garena.com",
        "User-Agent": (await Ua()),
        "Content-Type": "application/x-www-form-urlencoded",
        "Accept-Encoding": "gzip, deflate, br",
        "Connection": "close"}
    data = {
        "uid": uid,
        "password": password,
        "response_type": "token",
        "client_type": "2",
        "client_secret": "2ee44819e9b4598845141067b281621874d0d5d7af9d8f7e00c1e54715b7d1e3",
        "client_id": "100067"}
    async with aiohttp.ClientSession() as session:
        async with session.post(url, headers=headers, data=data) as response:
            if response.status != 200: return (None, None)
            data = await response.json()
            open_id = data.get("open_id")
            access_token = data.get("access_token")
            return (open_id, access_token) if open_id and access_token else (None, None)

async def InspectToken(access_token):
    url = f"https://100067.connect.garena.com/oauth/token/inspect?token={access_token}"
    headers = {
        "Connection": "close",
        "Host": "100067.connect.garena.com",
        "User-Agent": "GarenaMSDK/4.0.19P4(G011A ;Android 9;en;US;)"
    }
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(url, headers=headers) as response:
                if response.status != 200:
                    return None
                data = await response.json()
                if 'error' in data:
                    return None
                return int(data.get('platform', 2))
    except:
        return None


async def MajorLogin(payload):
    url = "https://loginbp.ppmainecoonghj.com/MajorLogin"
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    headers = refresh_headers(dict(Hr))
    headers['Host'] = 'loginbp.ppmainecoonghj.com'
    async with aiohttp.ClientSession() as session:
        async with session.post(url, data=payload, headers=headers, ssl=ssl_context) as response:
            if response.status == 200: return await response.read()
            return None

async def GetLoginData(base_url, payload, token):
    url = f"{base_url}/GetLoginData"
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    headers = refresh_headers(dict(Hr))
    headers['Authorization'] = f"Bearer {token}"
    headers['Host'] = 'clientbp.ppmainecoonghj.com'
    async with aiohttp.ClientSession() as session:
        async with session.post(url, data=payload, headers=headers, ssl=ssl_context) as response:
            if response.status == 200: return await response.read()
            return None

async def PingLogin():
    try:
        data = await aes_encrypt(b"", AES_KEY, AES_IV)
        headers = refresh_headers(dict(Hr))
        headers['Host'] = 'loginbp.ppmainecoonghj.com'
        headers['Authorization'] = 'Bearer'
        ssl_context = ssl.create_default_context()
        ssl_context.check_hostname = False
        ssl_context.verify_mode = ssl.CERT_NONE
        async with aiohttp.ClientSession() as session:
            await session.post(f"{LOGIN_URL}/Ping", data=data, headers=headers, ssl=ssl_context)
    except Exception:
        pass


async def xAuThSTarTuP(TarGeT, token, timestamp, key, iv, chat=False):
    account_hex = f"{int(TarGeT):016x}"
    timestamp_hex = f"{int(timestamp):08x}"
    encrypted_packet = await EnC_PacKeT(token.encode().hex(), key, iv)
    encrypted_packet_length = f"{len(encrypted_packet) // 2:08x}"
    prefix = f"{random.randint(101, 149):02x}15"
    if chat:
        return f"{prefix}{account_hex}{timestamp_hex}{encrypted_packet_length}{encrypted_packet}"
    ts2 = int(time.time())
    return f"{prefix}{account_hex}{timestamp_hex}00000000{ts2:08x}{encrypted_packet_length}{encrypted_packet}"


def load_account():
    account_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), ACCOUNTS_FILE)
    accounts = []
    try:
        with open(account_path, "r", encoding="utf-8") as account_file:
            for line in account_file:
                line = line.strip()
                if not line:
                    continue
                if ":" not in line:
                    continue
                uid, password = line.split(":", 1)
                uid = uid.strip()
                password = password.strip()
                if uid and password and uid != "UID" and password != "password":
                    accounts.append((uid, password))
    except OSError:
        pass
    if not accounts:
        print("Put accounts in account.txt as UID:password (one per line), then run again.")
        return None
    index = int(os.environ.get("ACCOUNT_INDEX", "0"))
    return accounts[index] if 0 <= index < len(accounts) else None


def equie_emote(JWT,url):
    url = f"{url}/ChooseEmote"

    headers = {
        "Accept-Encoding": "gzip",
        "Authorization": f"Bearer {JWT}",
        "Connection": "Keep-Alive",
        "Content-Type": "application/x-www-form-urlencoded",
        "Expect": "100-continue",

        "ReleaseVersion": "OB56",
            "X-GA-SV": str(int(time.time())),
        "User-Agent": "Dalvik/2.1.0 (Linux; U; Android 9; G011A Build/PI)",
        "X-GA": "v1 1",
        "X-Unity-Version": "2018.4.11f1",
    }

    data = bytes.fromhex("CA F6 83 22 2A 25 C7 BE FE B5 1F 59 54 4D B3 13")

    requests.post(url, headers=headers, data=data)


def ToK():
    while True:
        try:
            r = requests.get('https://tokens-asfufvfshnfkhvbb.francecentral-01.azurewebsites.net/ReQuesT?&type=ToKens')
            t = r.text
            i = t.find("ToKens : [")
            if i != -1:
                j = t.find("]", i)
                L = [x.strip(" '\"") for x in t[i+11:j].split(',') if x.strip()]
                if L:
                    with open("token.txt", "w") as f:
                        f.write(random.choice(L))
        except: pass
        time.sleep(5 * 60 * 60)

def GeTToK():
    with open("token.txt") as f: return f.read().strip()

Thread(target=ToK, daemon=True).start()


async def decode_team_packet(hex_packet):
    packet = bytes.fromhex(hex_packet)
    proto = sQ_pb2.recieved_chat()
    proto.ParseFromString(packet)
    return proto

async def cHTypE(H):
    if not H: return 'Squid'
    elif H == 1: return 'CLan'
    elif H == 2: return 'PrivaTe'

def _strip_emoji(text):
    out = []
    for ch in str(text):
        o = ord(ch)
        if o in (0xFE0F, 0x200D) or 0x1F000 <= o <= 0x1FAFF or 0x2600 <= o <= 0x27BF or 0x2B00 <= o <= 0x2BFF:
            continue
        if unicodedata.category(ch) in ('So', 'Sk'):
            continue
        out.append(ch)
    return ''.join(out)

async def SEndMsG(H, message, Uid, chat_id, key, iv):
    TypE = await cHTypE(H)
    message = _strip_emoji(message)
    if TypE == 'Squid': msg_packet = await xSEndMsgsQ(message, chat_id, key, iv)
    elif TypE == 'CLan': msg_packet = await xSEndMsg(message, 1, Uid, chat_id, key, iv)
    elif TypE == 'PrivaTe': msg_packet = await xSEndMsg(message, 2, Uid, Uid, key, iv)
    return msg_packet

async def SEndPacKeT(OnLinE, ChaT, TypE, PacKeT):
    if TypE == 'ChaT' and ChaT: state.whisper_writer.write(PacKeT); await state.whisper_writer.drain()
    elif TypE == 'OnLine': state.online_writer.write(PacKeT); await state.online_writer.drain()
    else: return 'UnsoPorTed TypE ! >> ErrrroR (:():)'

async def _run_api(func, *args):
    try:
        return await asyncio.to_thread(func, *args)
    except AttributeError:
        loop = asyncio.get_event_loop()
        return await loop.run_in_executor(None, func, *args)
