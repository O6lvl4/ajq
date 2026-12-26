# native and wasm builds of aljq, with times
t(){ local s=$(date +%s.%N); "${@:2}" >/tmp/b_$1 2>&1 || { echo "$1 BUILD FAILED"; grep -vE "^\s*$" /tmp/b_$1 | head -${ERR:-30}; }; printf '%s %.1fs\n' $1 $(echo "$(date +%s.%N)-$s"|bc); }
rm -f ~/bin/aljq ~/bin/aljq.wasm
t native $A build --release src/main.almd -o ~/bin/aljq & t wasm $A build src/main.almd --target wasm -o ~/bin/aljq.wasm & wait
[ -f ~/bin/aljq.wasm ] && ~/bin/wasmtime compile ~/bin/aljq.wasm -o ~/bin/aljq.cwasm; ls -la ~/bin | awk '{print $5,$9}' | grep aljq
