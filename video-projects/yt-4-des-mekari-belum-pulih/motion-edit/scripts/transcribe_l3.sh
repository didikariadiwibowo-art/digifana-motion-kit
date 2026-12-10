#!/bin/bash
# large-v3 per potongan -> analysis/chunks-l3/NNN.json (kata + DTW)
cd "$(dirname "$0")/.."
mkdir -p analysis/chunks-l3
P="Kenapa Mekari belum pulih juga? Teman-teman, Mekari, Qontak, Talenta, Jurnal, Mekari Sign, Flex, Klikpajak, Suwandi Soh, CEO, BSSN, malware, serangan siber, maintenance, pemeliharaan darurat, gajian, payroll, admin HR, admin CS, chatbot, CRM, broadcast, WhatsApp, marketplace, Direktorat Jenderal Pajak, forensik, ahli independen, infrastruktur, Limited Operations, OTP, password, internet banking, backup, pihak ketiga, data bocor."
for f in analysis/chunks/*.wav; do
  b=$(basename "$f" .wav); o=analysis/chunks-l3/$b; [ -s "$o.json" ] && continue
  whisper-cli -m ~/.cache/hyperframes/whisper/models/ggml-large-v3.bin -l id -bs 1 -bo 1 -mc 0 -t 8 -nfa -dtw large.v3 -ojf -of "$o" --prompt "$P" -f "$f" >/dev/null 2>&1
  echo "$(date +%T) $o"
done
echo DONE
