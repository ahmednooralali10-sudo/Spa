import asyncio
import json
import os
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor

from flask import Flask, jsonify, request, Response
import requests

from xAyOuBDeC import (
    AutH_Chat, DeCode_PackEt, DecRypTLoGinDaTa, DecRypTMajoRLoGin,
    EncRypTGetLoginData, EncRypTMajoRLoGin, ExiT, GeNeRaTeAccEss, GeTSQDaTa,
    GetLoginData, InspectToken, MajorLogin, OpEnSq, PingLogin, SEndMsG,
    SEndPacKeT, SEnd_InV, TCP_KEEPALIVE_SEC, cHSq, equie_emote, load_account,
    state, xAuThSTarTuP
)

print = lambda *args, **kwargs: None

try:
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
except Exception:
    pass


async def xAyOuB_CMD(size, target_uid, key, iv, region, chat_type=2, chat_id=None):
    if chat_id is None:
        chat_id = target_uid
    leave_pkt = await ExiT(target_uid, key, iv)
    await SEndPacKeT(state.whisper_writer, state.online_writer, 'OnLine', leave_pkt)
    await asyncio.sleep(0.5)
    PAc = await OpEnSq(key, iv, region)
    await SEndPacKeT(state.whisper_writer, state.online_writer, 'OnLine', PAc)
    C = await cHSq(size, target_uid, key, iv, region)
    await asyncio.sleep(0.5)
    await SEndPacKeT(state.whisper_writer, state.online_writer, 'OnLine', C)
    V = await SEnd_InV(size, target_uid, key, iv, region)
    await asyncio.sleep(0.5)
    await SEndPacKeT(state.whisper_writer, state.online_writer, 'OnLine', V)
    await asyncio.sleep(3.5)
    E = await ExiT(None, key, iv)
    await SEndPacKeT(state.whisper_writer, state.online_writer, 'OnLine', E)
    return True, f"Squad {size} invite sent"


async def xAyOuB_KpA(writer):
    try:
        while True:
            await asyncio.sleep(TCP_KEEPALIVE_SEC)
            writer.write(bytes.fromhex('0215'))
            await writer.drain()
    except Exception:
        pass


async def xAyOuB_TcP(ip, port, key, iv, AutHToKen, reconnect_delay=0.5):
    while True:
        try:
            reader, writer = await asyncio.open_connection(ip, int(port))
            state.online_writer = writer
            bytes_payload = bytes.fromhex(AutHToKen)
            state.online_writer.write(bytes_payload)
            await state.online_writer.drain()
            asyncio.create_task(xAyOuB_KpA(writer))
            while True:
                data2 = await reader.read(9999)
                if not data2: break
                if data2.hex().startswith('0500') and len(data2.hex()) > 1000:
                    try:
                        print(data2.hex()[10:])
                        packet = await DeCode_PackEt(data2.hex()[10:])
                        print(packet)
                        packet = json.loads(packet)
                        OwNer_UiD, CHaT_CoDe, SQuAD_CoDe = await GeTSQDaTa(packet)
                    except:
                        if data2.hex().startswith('0500') and len(data2.hex()) > 1000:
                            try:
                                print(data2.hex()[10:])
                                packet = await DeCode_PackEt(data2.hex()[10:])
                                print(packet)
                                packet = json.loads(packet)
                                OwNer_UiD, CHaT_CoDe, SQuAD_CoDe = await GeTSQDaTa(packet)
                            except:
                                pass
            if state.online_writer:
                state.online_writer.close(); await state.online_writer.wait_closed(); state.online_writer = None
        except Exception as e: print(f"- ErroR With {ip}:{port} - {e}"); state.online_writer = None
        await asyncio.sleep(reconnect_delay)


EXAMPLES = {'5': '/xAyOuB?5=UID', '6': '/xAyOuB?6=UID'}

NEEDS_BOT = {'5', '6'}

_background_tasks = set()


def xAyOuB_OK(xAyOuB_HTTP_CMD, result):
    return 200, {"ok": True, "command": xAyOuB_HTTP_CMD, "result": result}

def xAyOuB_ERR(xAyOuB_HTTP_CMD, error, xAyOuB_STAT=400):
    return xAyOuB_STAT, {"ok": False, "command": xAyOuB_HTTP_CMD, "error": error,
                    "use": EXAMPLES.get(xAyOuB_HTTP_CMD, "/xAyOuB")}

def xAyOuB_RST(xAyOuB_HTTP_CMD, ok, reply):
    if ok:
        return xAyOuB_OK(xAyOuB_HTTP_CMD, reply)
    return 200, {"ok": False, "command": xAyOuB_HTTP_CMD, "result": reply}

def xAyOuB_UID(params, xAyOuB_HTTP_CMD):
    value = str(params.get(xAyOuB_HTTP_CMD, "")).strip()
    if not value.isdigit():
        return None
    return value

async def xAyOuB_R5(params):
    uid = xAyOuB_UID(params, "5")
    if uid is None:
        return xAyOuB_ERR("5", "UID must be a number")
    ok, reply = await xAyOuB_CMD(5, uid, state.key, state.iv, state.region)
    return xAyOuB_RST("5", ok, reply)

async def xAyOuB_R6(params):
    uid = xAyOuB_UID(params, "6")
    if uid is None:
        return xAyOuB_ERR("6", "UID must be a number")
    ok, reply = await xAyOuB_CMD(6, uid, state.key, state.iv, state.region)
    return xAyOuB_RST("6", ok, reply)


ROUTES = {
    "5": xAyOuB_R5,
    "6": xAyOuB_R6,
}


import logging


app = Flask(__name__)

_PRIORITY = ["changebio", "5", "6", "join", "ghost", "lag", "msg", "spm",
             "stp", "exit", "info", "check", "bio", "help", "admin"]


from flask import Response

SOURCE_NAME = "CreaTe"


def xAyOuB_STY(result):
    if isinstance(result, list):
        result = chr(10).join(str(x) for x in result)
    text = str(result)
    exact = {
        'Squad joined': 'SQUaD jOiNeD',
        'Join failed': 'jOiN FaiLeD',
        'Sending squad messages': 'SeNDiNG SQUaD MeSSaGeS',
        'Spam started': 'SPaM STaRTeD',
        'Spam stopped': 'SPaM STOPPeD',
        'No active spam': 'No aCTiVe SPaM',
        'Left the squad': 'LeFT THe SQUaD',
        'No squad reply': 'No SQUaD RePLy',
        'Bot UID missing': 'BoT UiD MiSSiNG',
    }
    if text in exact:
        return exact[text]
    if text.startswith('Lag started on '):
        return 'LaG STaRTeD On ' + text[15:]
    if text.startswith('Lag done '):
        return 'LaG DoNe ' + text[9:]
    if text.startswith('Squad ') and text.endswith(' invite sent'):
        return 'SQUaD ' + text[6:-12] + ' iNViTe SeNT'
    if text.startswith('In ') and ' as ' in text:
        code, name = text[3:].split(' as ', 1)
        return 'In ' + code + ' aS ' + name
    return text


def xAyOuB_FMT(payload):
    head = 'DoNe' if payload.get('ok') else 'FaiLeD'
    result = payload.get('result', payload.get('error', ''))
    return f"SenD ?  =>  {head}  {SOURCE_NAME}\nReSuLT => {xAyOuB_STY(result)}\n"


def xAyOuB_ON():
    return bool(state.key and state.iv and state.online_writer
                and state.loop
                and state.loop.is_running())


def xAyOuB_PAR():
    params = {}
    for source in (request.args, request.form):
        for key, value in source.items():
            params[key.lower()] = value
    if request.is_json:
        data = request.get_json(silent=True)
        if isinstance(data, dict):
            for key, value in data.items():
                params[str(key).lower()] = value
    return params


@app.route("/", methods=["GET"])
def xAyOuB_IDX():
    return jsonify({"ok": True, "bot_online": xAyOuB_ON(),
                    "endpoint": "/xAyOuB", "commands": EXAMPLES})


@app.route("/xAyOuB", methods=["GET", "POST"])
def xAyOuB_HTTP():
    params = xAyOuB_PAR()
    xAyOuB_HTTP_CMD = None
    for name in _PRIORITY:
        if name in params and name in ROUTES:
            xAyOuB_HTTP_CMD = name
            break
    if xAyOuB_HTTP_CMD is None:
        return Response(xAyOuB_FMT({"ok": False, "error": "No command given"}), xAyOuB_STAT=400, mimetype="text/plain")
    if xAyOuB_HTTP_CMD in NEEDS_BOT and not xAyOuB_ON():
        return Response(xAyOuB_FMT({"ok": False, "error": "Bot is not online yet"}), xAyOuB_STAT=503, mimetype="text/plain")
    try:
        if state.loop is not None and state.loop.is_running():
            future = asyncio.run_coroutine_threadsafe(ROUTES[xAyOuB_HTTP_CMD](params), state.loop)
            xAyOuB_STAT, payload = future.result(timeout=60)
        else:
            xAyOuB_STAT, payload = asyncio.run(ROUTES[xAyOuB_HTTP_CMD](params))
    except Exception as e:
        return Response(xAyOuB_FMT({"ok": False, "error": str(e)}), xAyOuB_STAT=500, mimetype="text/plain")
    return Response(xAyOuB_FMT(payload), xAyOuB_STAT=xAyOuB_STAT, mimetype="text/plain")


def xAyOuB_API():
    port = int(os.environ.get("PORT", "5000"))
    logging.getLogger('werkzeug').disabled = True
    app.logger.disabled = True
    from werkzeug.serving import make_server
    make_server('0.0.0.0', port, app, threaded=True).serve_forever()


def xAyOuB_STRT():
    thread = threading.Thread(target=xAyOuB_API, daemon=True)
    thread.start()
    return thread


async def xAyOuB_MAIN():
    state.loop = asyncio.get_running_loop()
    state.key = None
    state.iv = None
    account = load_account()
    if not account:
        return None
    Uid, Pw = account
    open_id, access_token = await GeNeRaTeAccEss(Uid, Pw)
    if not open_id or not access_token: print("Error - Could not get access token!"); return None
    platform_id = 2
    PyL = await EncRypTMajoRLoGin(open_id, access_token, platform_id)
    MajoRLoGinResPonsE = await MajorLogin(PyL)
    if not MajoRLoGinResPonsE:
        try:
            platform_id = await InspectToken(access_token)
        except:
            platform_id = 2
        PyL = await EncRypTMajoRLoGin(open_id, access_token, platform_id)
        MajoRLoGinResPonsE = await MajorLogin(PyL)
        if not MajoRLoGinResPonsE: print("Error - Account is banned or not created!"); return None
    MajoRLoGinauTh = await DecRypTMajoRLoGin(MajoRLoGinResPonsE)
    UrL = MajoRLoGinauTh.url
    print(UrL)
    state.region = MajoRLoGinauTh.region
    state.ToKen = MajoRLoGinauTh.token
    TarGeT = MajoRLoGinauTh.account_uid
    state.bot_uid = TarGeT
    key = MajoRLoGinauTh.key
    iv = MajoRLoGinauTh.iv
    state.key = key
    state.iv = iv
    timestamp = MajoRLoGinauTh.timestamp
    await PingLogin()
    PyL2 = await EncRypTGetLoginData(open_id, access_token, platform_id)
    LoGinDaTa = await GetLoginData(UrL, PyL2, state.ToKen)
    if not LoGinDaTa: print("Error - Could not get port from login data!"); return None
    LoGinDaTaUncRypTinG = await DecRypTLoGinDaTa(LoGinDaTa)
    OnLinePorTs = LoGinDaTaUncRypTinG.Online_IP_Port
    ChaTPorTs = LoGinDaTaUncRypTinG.AccountIP_Port
    if ':' not in OnLinePorTs:
        OnLinePorTs = "0.0.0.0:0"
    if ':' not in ChaTPorTs:
        ChaTPorTs = "0.0.0.0:0"
    OnLineiP, OnLineporT = OnLinePorTs.split(":")
    ChaTiP, ChaTporT = ChaTPorTs.split(":")
    acc_name = LoGinDaTaUncRypTinG.AccountName
    print(f'Token received (length {len(state.ToKen)})')
    equie_emote(state.ToKen, UrL)
    OnLineAutHToKen = await xAuThSTarTuP(int(TarGeT), state.ToKen, int(timestamp), key, iv)
    await asyncio.sleep(1)
    task2 = asyncio.create_task(xAyOuB_TcP(OnLineiP, OnLineporT, key, iv, OnLineAutHToKen))
    sys.stdout.write(f"ReGiON       =>   {state.region}\nNaMe         =>   {acc_name}\nUiD          =>   {TarGeT}\nDeV          =>   @ZrZBaN\nDeV          =>   @FZiKo\nTeaM         =>   XcT x TeaM\naPi          =>   http://127.0.0.1:{os.environ.get('PORT', '5000')}/xAyOuB\n\nGeT          =>   xAyOuB?5=UiD\nGeT          =>   xAyOuB?6=UiD\n")
    await task2

async def xAyOuB_LOOP():
    startup_delay = float(os.environ.get('START_DELAY', '0'))
    if startup_delay:
        await asyncio.sleep(startup_delay)
    while True:
        try: await asyncio.wait_for(xAyOuB_MAIN(), timeout=7 * 60 * 60)
        except asyncio.TimeoutError: print("Token expired! Restarting...")
        except Exception as e: print(f"Error - {e} => Restarting..."); await asyncio.sleep(5)


def xAyOuB_ACCTS():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'account.txt')
    accounts = []
    try:
        with open(path, encoding='utf-8') as handle:
            for line in handle:
                line = line.strip()
                if ':' in line:
                    uid, password = line.split(':', 1)
                    if uid.strip() and password.strip():
                        accounts.append((uid.strip(), password.strip()))
    except OSError:
        pass
    return accounts


def xAyOuB_GATE(accounts):
    parent = Flask('multi_account_api')
    workers = [f"http://127.0.0.1:{5101 + i}" for i in range(len(accounts))]
    api_key = os.environ.get('API_KEY', '')
    running = {}

    @parent.before_request
    def xAyOuB_AUTH():
        if api_key and request.headers.get('X-API-Key') != api_key:
            return jsonify(ok=False, error='Missing or invalid X-API-Key'), 401

    @parent.route('/')
    def xAyOuB_STAT():
        result = []
        for base in workers:
            try:
                result.append(requests.get(base + '/', timeout=3).json())
            except Exception:
                result.append({'ok': False, 'bot_online': False})
        return jsonify(ok=True, accounts=len(accounts), workers=result,
                       endpoint='/xAyOuB')

    @parent.route('/xAyOuB', methods=['GET', 'POST'])
    def xAyOuB_HTTP_CMD():
        params = request.args.to_dict(flat=True)
        params.update(request.form.to_dict(flat=True))
        params = {str(key).lower(): value for key, value in params.items()}
        stop_uid = str(params.get('stop', '')).strip()
        if stop_uid:
            event = running.pop(stop_uid, None)
            if event:
                event.set()
                return Response(f'Loop stopped for {stop_uid}\n', mimetype='text/plain')
            return Response(f'No active loop for {stop_uid}\n', mimetype='text/plain')

        target_uid = str(params.get('5', params.get('6', ''))).strip()
        if not target_uid or not target_uid.isdigit():
            return Response('UID is required in 5=UID or 6=UID\n', xAyOuB_STAT=400, mimetype='text/plain')
        if target_uid in running:
            return Response(f'Loop already running for {target_uid}\n', mimetype='text/plain')

        requested = '6' if '6' in params and '5' not in params else '5'
        base_size = 6 if requested == '6' else 5
        stop_event = threading.Event()
        running[target_uid] = stop_event

        def xAyOuB_RnD():
            def xAyOuB_SeND(index_base):
                xAyOuB_IDX, base = index_base
                if stop_event.is_set():
                    return 499, 'stopped'
                size = base_size if xAyOuB_IDX % 2 == 0 else (5 if base_size == 6 else 6)
                worker_params = {str(size): target_uid}
                time.sleep(xAyOuB_IDX * 3)
                try:
                    response = requests.get(base + '/xAyOuB', params=worker_params, timeout=60)
                    return response.status_code, response.text.strip()
                except Exception as exc:
                    return 502, str(exc)
            with ThreadPoolExecutor(max_workers=len(workers)) as pool:
                return list(pool.map(xAyOuB_SeND, enumerate(workers)))

        def xAyOuB_LoOp():
            try:
                while not stop_event.is_set():
                    xAyOuB_RnD()
                    stop_event.wait(float(os.environ.get('LOOP_DELAY', '10')))
            finally:
                running.pop(target_uid, None)

        threading.Thread(target=xAyOuB_LoOp, daemon=True).start()
        return Response(f'Loop started for {target_uid}\n', mimetype='text/plain')

    parent.run(host='0.0.0.0', port=int(os.environ.get('PORT', '5000')), threaded=True)


def xAyOuB_RnU():
    accounts = xAyOuB_ACCTS()
    if not accounts:
        raise SystemExit('No valid accounts found in account.txt')
    processes = []
    try:
        for xAyOuB_IDX, _account in enumerate(accounts):
            env = os.environ.copy()
            env['WORKER_MODE'] = '1'
            env['ACCOUNT_INDEX'] = str(xAyOuB_IDX)
            env['PORT'] = str(5101 + xAyOuB_IDX)
            env['START_DELAY'] = str(xAyOuB_IDX * 3)
            processes.append(subprocess.Popen([sys.executable, __file__], env=env))
        xAyOuB_GATE(accounts)
    finally:
        for process in processes:
            process.terminate()


if __name__ == '__main__':
    if os.environ.get('WORKER_MODE') == '1':
        xAyOuB_STRT()
        asyncio.run(xAyOuB_LOOP())
    else:
        xAyOuB_RnU()
