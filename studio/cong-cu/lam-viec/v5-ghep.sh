# Ghép phim thử v5: bash v5-ghep.sh <phim> <mảnh.js ...> ; V=4 để dựng bằng máy cũ (so trước và sau)
cd "$(dirname "$0")/../.."; S=cong-cu/lam-viec; F=$1; shift
bash $S/ghep31.sh
{ awk '/^const CANHMAT=/{exit} {print}' scenes/hat-gao-be.js | sed "s#'./hat-gao-be\.#'./$F.#g; s#^sang4();#import { sang5 } from '../src/ve5.js'; import { KHO5, moi5, kinh5, ria5 } from '../src/kho-nhan-vat.js'; import * as C5 from '../src/canh5.js'; import * as BT from '../src/binh-tra.js'; import * as CV from '../src/cho-ven.js'; if($([ "$V" = 4 ] && echo 0 || echo 1)){ globalThis.__V5=1; sang5(); } else sang4();#"; for f in "$@"; do cat $S/$f; done; } > scenes/$F.js
