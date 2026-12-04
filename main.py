import os,json,re
M={"happy":"yay","sad":"sorry","tired":"rest","anxious":"breathe","angry":"vent","excited":"woohoo","lonely":"beside","bored":"game"}
W=lambda s:re.findall(r"[^\W_]+",s)
N=lambda s:[w for w in W(s) if w!="I" and w[0].isupper()]
def solve(c):
 name=c["name"];msg=c["message"];hist=c["history"]
 mw={w.lower() for w in W(msg) if len(w)>=3}
 rec=[]
 for h in hist:
  if h.startswith("user: "):
   line=h[6:]
   if any(len(w)>=3 and w.lower() in mw for w in W(line)):
    for n in N(line):
     if n not in rec:rec.append(n)
 reply=f"{name}, {M[c['mood']]} now."
 if rec:reply+=" I remember "+" ".join(rec)+"."
 prev=None
 for h in hist:
  if h.startswith("companion: "):prev=h[11:]
 if len(reply)>400:reply=name+" "+M[c['mood']]+(" "+" ".join(rec) if rec else "")
 while prev is not None and [w.lower() for w in W(reply)]==[w.lower() for w in W(prev)]:
  reply=reply[:-1]+" now." if reply.endswith(".") else reply+" now"
 mn=[]
 for n in N(msg):
  if n not in mn:mn.append(n)
 rem=[];cur=""
 for n in mn:
  if cur and len(cur)+1+len(n)>100:rem.append(cur);cur=n
  else:cur=(cur+" "+n).strip()
 if cur:rem.append(cur)
 return {"reply":reply,"remember":rem}
def main():
 inp=os.environ.get("MAKEFUN_INPUT_DIR","/input")
 out=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
 os.makedirs(out,exist_ok=True)
 for fn in sorted(os.listdir(inp)):
  if fn.endswith(".in"):
   with open(os.path.join(inp,fn),encoding="utf-8") as f:c=json.load(f)
   with open(os.path.join(out,fn[:-3]+".out"),"w",encoding="utf-8",newline="\n") as f:
    f.write(json.dumps(solve(c),ensure_ascii=False,separators=(",",":"))+"\n")
if __name__=="__main__":main()
