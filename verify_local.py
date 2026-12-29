import compileall,sys
ok=compileall.compile_dir(".",quiet=1,maxlevels=1)
print("compileall:","ok" if ok else "FAIL")
try:
 import harness; print("import harness: ok")
except Exception as e:
 print("import harness: FAIL",type(e).__name__,e); ok=False
print("note: NOT an official dev-task result; see ARTIFACTS.md")
sys.exit(0 if ok else 1)
