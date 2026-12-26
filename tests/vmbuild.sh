# native and wasm builds of ajq, with times
t(){ local s=$(date +%s.%N); "${@:2}" >/tmp/b_$1 2>&1 || { echo "$1 BUILD FAILED"; grep -vE "^\s*$" /tmp/b_$1 | head -${ERR:-30}; }; printf '%s %.1fs\n' $1 $(echo "$(date +%s.%N)-$s"|bc); }
rm -f ~/bin/ajq ~/bin/ajq.wasm
t native $A build --release src/main.almd -o ~/bin/ajq & t wasm $A build src/main.almd --target wasm -o ~/bin/ajq.wasm & wait
[ -f ~/bin/ajq.wasm ] && ~/bin/wasmtime compile ~/bin/ajq.wasm -o ~/bin/ajq.cwasm; ls -la ~/bin | awk '{print $5,$9}' | grep ajq
