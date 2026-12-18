#!/bin/zsh
# Narración más natural: frases cortas, ritmo pausado y pausas de respiración.
# Usa la mejor voz Paulina disponible (Premium/Mejorada si está instalada).
VOZ="${1:-$(say -v '?' | grep -E '^Paulina \((Premium|Mejorada|Enhanced)\)' | head -1 | sed -E 's/ +es_MX.*//')}"
[ -z "$VOZ" ] && VOZ="Paulina"
echo "Voz: $VOZ"
while IFS='|' read -r n t; do
  t2=$(print -r -- "$t" | perl -CS -pe 's/([.!?])\s+/$1 [[slnc 450]] /g; s/,\s+/, [[slnc 170]] /g; s/:\s+/: [[slnc 250]] /g; s/¡/[[slnc 80]] ¡/g')
  say -v "$VOZ" -r ${RATE:-165} -o "n$n.aiff" "[[slnc 150]] $t2" && afconvert -f WAVE -d LEI16@24000 "n$n.aiff" "n$n.wav" && rm "n$n.aiff"
done < guion.txt
