# -*- coding: utf-8 -*-
"""载入 v6.2.0 的 zhCN.lua（ZH 表与 L 赋值），供 v7 复用旧译。"""
import os
from lupa import LuaRuntime

HERE = os.path.dirname(os.path.abspath(__file__))


def load_v6(path=None):
    if path is None:
        # 基准：优先用仓库里当前 localization/zhCN.lua（含全部已译条目），退回 v6 词典副本
        cur = os.path.join(os.path.dirname(HERE), "localization", "zhCN.lua")
        path = cur if os.path.exists(cur) else os.path.join(HERE, "zhCN_v620.lua")
    lua = LuaRuntime(unpack_returned_tuples=False)
    src = open(path, encoding="utf-8").read()
    loader = lua.eval(
        "function(src)\n"
        "  local NS = {}\n"
        "  local L = setmetatable({}, {__index=function(t,k) local v=tostring(k) rawset(t,k,v) return v end})\n"
        "  NS.L = L\n"
        "  function GetLocale() return 'zhCN' end\n"
        "  local f = assert(load(src, 'zhCN.lua'))\n"
        "  f('CaerdonWardrobe', NS)\n"
        "  local zh, lk = {}, {}\n"
        "  for k, v in pairs(NS.ZH or {}) do zh[k] = v end\n"
        "  for k, v in pairs(L) do lk[k] = v end\n"
        "  return zh, lk\n"
        "end"
    )
    zh, lk = loader(src)
    zh = {k: v for k, v in zh.items()}
    # L 里只有真正赋过值的键（不等同于键自身的）才算译文
    lkeys = {k: v for k, v in lk.items() if isinstance(v, str) and v != k}
    return zh, lkeys


def load_dict_py(path):
    """读取 tr_*.py 里的 TR 字典。"""
    ns = {}
    exec(compile(open(path, encoding="utf-8").read(), path, "exec"), ns)
    return dict(ns["TR"])


if __name__ == "__main__":
    zh, lk = load_v6()
    print("v6 ZH:", len(zh), "v6 L:", len(lk))
