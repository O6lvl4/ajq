# aljq

jq filters, run by a program written in [Almide](https://github.com/almide/almide). It builds for native and for WebAssembly.

aljq exists to test the Almide compiler with a real program: every answer is compared with the original jq.

## Build

aljq needs compiler fixes that are not in a release yet: almide/almide [#5667](https://github.com/almide/almide/pull/5667) for WebAssembly and [#5668](https://github.com/almide/almide/pull/5668) for the verified native renderer.

```sh
almide build --release src/main.almd -o aljq
almide build src/main.almd --target wasm -o aljq.wasm
echo '{"a":[1,2]}' | ./aljq '.a[]'
```

## Compare with jq

```sh
python3 tests/compare.py jq ./aljq
python3 tests/compare.py jq wasmtime run aljq.wasm
```

Against jq 1.8.2, 137 of the 139 cases agree, on native and on WebAssembly. Two differ:

- Numbers are not always printed with the spelling they had in the filter: `1.0` prints as `1`.
- `{(1): 2}` fails when it runs, with exit code 5. jq refuses it before running, with exit code 3.

aljq covers part of the jq language, not all of it.
