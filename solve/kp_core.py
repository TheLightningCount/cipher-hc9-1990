#!/usr/bin/env python3
"""Wrapper for kp.so + synthetic self-test of the HC-9 known-plaintext attack (model-drafted, M)."""
import ctypes, os, random, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__))
_lib=ctypes.CDLL(os.path.join(HERE,"kp.so"))
_lib.kp_recover3.restype=ctypes.c_double
_lib.kp_recover3.argtypes=[ctypes.POINTER(ctypes.c_int),ctypes.POINTER(ctypes.c_int),ctypes.c_int,ctypes.c_int,ctypes.c_long,ctypes.c_int,ctypes.c_double,ctypes.c_double,ctypes.c_uint64,ctypes.POINTER(ctypes.c_uint8),ctypes.POINTER(ctypes.c_byte)]
_lib.kp_recover.restype=ctypes.c_double
_lib.kp_recover.argtypes=[ctypes.POINTER(ctypes.c_int),ctypes.POINTER(ctypes.c_int),ctypes.c_int,ctypes.c_int,ctypes.c_long,
                          ctypes.c_int,ctypes.c_double,ctypes.c_double,ctypes.c_uint64,ctypes.POINTER(ctypes.c_uint8),ctypes.POINTER(ctypes.c_byte)]
_lib.msg2_brute2.restype=ctypes.c_double
_lib.msg2_brute2.argtypes=[ctypes.POINTER(ctypes.c_int),ctypes.c_int,ctypes.POINTER(ctypes.c_uint8),ctypes.POINTER(ctypes.c_int),
                           ctypes.POINTER(ctypes.c_uint8),ctypes.POINTER(ctypes.c_float),ctypes.c_int,ctypes.POINTER(ctypes.c_uint8),ctypes.POINTER(ctypes.c_int)]
SZ=(29,31,33,34,35)
QUAD=np.fromfile("/home/claude/ciphers/common/quad.bin",dtype=np.float32)
def ints(s): return np.array([ord(c)-65 for c in s],dtype=np.int32)
def txt(a): return "".join(chr(65+int(v)) for v in a)
def line_of(card,pos,wrev):
    b=[card[r][pos[r]] for r in range(5)]; w=(8,4,2,1) if wrev else (1,2,4,8)
    return 15-sum(w[k]*(b[k]^b[k+1]) for k in range(4))
def encipher(text,card,starts,alph,wrev):
    out=[]
    for i,ch in enumerate(text):
        pos=[(starts[r]+i+1)%SZ[r] for r in range(5)]; out.append(chr(65+alph[line_of(card,pos,wrev)][ord(ch)-65]))
    return "".join(out)
def recover3(P,C,wrev,iters,restarts,T0,T1,seed):
    Pi,Ci=ints(P),ints(C); outB=np.zeros(5*35,dtype=np.uint8); outSub=np.zeros(16*26,dtype=np.int8)
    sc=_lib.kp_recover3(Pi.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),Ci.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),len(Pi),int(wrev),int(iters),int(restarts),float(T0),float(T1),ctypes.c_uint64(seed),outB.ctypes.data_as(ctypes.POINTER(ctypes.c_uint8)),outSub.ctypes.data_as(ctypes.POINTER(ctypes.c_byte)))
    card=[[int(outB[r*35+u]) for u in range(SZ[r])] for r in range(5)]; sub=[[int(outSub[l*26+k]) for k in range(26)] for l in range(16)]
    return int(sc),card,sub
def recover(P,C,wrev,iters,restarts,T0,T1,seed):
    Pi,Ci=ints(P),ints(C); outB=np.zeros(5*35,dtype=np.uint8); outSub=np.zeros(16*26,dtype=np.int8)
    sc=_lib.kp_recover(Pi.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),Ci.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),len(Pi),int(wrev),
                       int(iters),int(restarts),float(T0),float(T1),ctypes.c_uint64(seed),
                       outB.ctypes.data_as(ctypes.POINTER(ctypes.c_uint8)),outSub.ctypes.data_as(ctypes.POINTER(ctypes.c_byte)))
    card=[[int(outB[r*35+u]) for u in range(SZ[r])] for r in range(5)]
    sub=[[int(outSub[l*26+k]) for k in range(26)] for l in range(16)]
    return int(sc),card,sub
def build_full(sub):
    """complete each line to a full involution; known mask marks the recovered cells."""
    alph=[[0]*26 for _ in range(16)]; known=[[0]*26 for _ in range(16)]
    for l in range(16):
        used=set()
        for a in range(26):
            if sub[l][a]!=-1: alph[l][a]=sub[l][a]; known[l][a]=1; used.add(a)
        free=[x for x in range(26) if x not in used]
        # pair leftovers as an involution (arbitrary); if odd one maps to itself
        i=0
        while i+1<len(free): x,y=free[i],free[i+1]; alph[l][x]=y; alph[l][y]=x; i+=2
        if i<len(free): alph[l][free[i]]=free[i]
    return alph,known
def verify_msg1(card,alph,P,C,wrev):
    return encipher(P,card,[0,0,0,0,0],alph,wrev)==C
def brute_msg2(C2,card,alph,known,wrev):
    Ci=ints(C2); cf=np.zeros(5*35,dtype=np.uint8)
    for r in range(5):
        for u in range(SZ[r]): cf[r*35+u]=card[r][u]
    al=np.array([alph[l][k] for l in range(16) for k in range(26)],dtype=np.int32)
    kn=np.array([known[l][k] for l in range(16) for k in range(26)],dtype=np.uint8)
    outS=np.zeros(5,dtype=np.uint8); outP=np.zeros(len(Ci),dtype=np.int32)
    sc=_lib.msg2_brute2(Ci.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),len(Ci),cf.ctypes.data_as(ctypes.POINTER(ctypes.c_uint8)),
                        al.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),kn.ctypes.data_as(ctypes.POINTER(ctypes.c_uint8)),
                        QUAD.ctypes.data_as(ctypes.POINTER(ctypes.c_float)),int(wrev),
                        outS.ctypes.data_as(ctypes.POINTER(ctypes.c_uint8)),outP.ctypes.data_as(ctypes.POINTER(ctypes.c_int)))
    return sc,txt(outS),txt(outP),[known[l] for l in range(16)]
def random_reciprocal(rng):
    letters=list(range(26)); rng.shuffle(letters); a=[0]*26
    for i in range(0,26,2): a[letters[i]]=letters[i+1]; a[letters[i+1]]=letters[i]
    return a
