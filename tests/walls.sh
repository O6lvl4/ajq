# why the native build leaves the verified renderer, if it does, and why wasm has no full certificate
rm -f /tmp/wall.log; ALMIDE_NATIVE_WALL_LOG=/tmp/wall.log ALMIDE_RUN_PROJECT_DIR=/tmp/pp $A build --release src/main.almd -o /tmp/x 2>&1 | tail -1; [ -f /tmp/wall.log ] && cut -c1-500 /tmp/wall.log; $A build src/main.almd --target wasm -o /tmp/x.wasm 2>&1 | grep -E "UNCERT|Built|error" 
