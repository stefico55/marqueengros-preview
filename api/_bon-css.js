module.exports = `body{margin:0;background:#fff;color:#14171C;font-family:'Inter',system-ui,sans-serif;font-size:15px;line-height:1.5}
*{box-sizing:border-box}
/* ===== Bon de commande : feuille A4 portrait ===== */
.paper{width:210mm;min-height:297mm;margin:0 auto;background:#fff;color:#14171C;padding:14mm 14mm 12mm;position:relative;overflow:hidden;box-shadow:0 2px 6px rgba(0,0,0,.08),0 18px 50px rgba(20,23,28,.14);display:flex;flex-direction:column;font-size:11.5px;line-height:1.45}
.paper .wm{position:absolute;left:0;right:0;top:42%;text-align:center;font:900 190px/1 'Inter Tight',sans-serif;color:rgba(200,40,40,.07);transform:rotate(-24deg);pointer-events:none;letter-spacing:.06em}
.p-head{display:flex;justify-content:space-between;align-items:flex-start;gap:20px}
.p-band{margin:-14mm -14mm 12px;padding:8mm 14mm;background:#14171C;display:flex;justify-content:space-between;align-items:center;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.p-band img{height:30px;display:block}
.p-band span{color:#fff;font:600 11px 'IBM Plex Mono',monospace;letter-spacing:.2em;text-transform:uppercase}
.paper *{-webkit-print-color-adjust:exact;print-color-adjust:exact}
.p-seller{margin-top:0;font-size:10.5px;color:#555C66;line-height:1.5}
.p-doc{text-align:right}
.p-kicker{font:600 11px 'IBM Plex Mono',monospace;letter-spacing:.18em;text-transform:uppercase;color:#7A818B}
.p-no{font:800 17px/1.2 'Inter Tight',sans-serif;letter-spacing:.02em;margin-top:3px}
.p-date{font:500 11px 'IBM Plex Mono',monospace;color:#555C66;margin-top:3px}
.p-rule{height:1px;background:#D5D8DC;margin:16px 0 18px}
.p-cards{display:grid;grid-template-columns:1fr 1fr;gap:12px}.p-card.w{grid-column:span 2}
.p-card{border:1px solid #D5D8DC;padding:11px 13px}
.p-card h3{margin:0 0 6px;font:600 9.5px 'IBM Plex Mono',monospace;letter-spacing:.14em;text-transform:uppercase;color:#7A818B}
.p-card p{margin:0}
.p-card b{font-size:13px}
.p-sec{margin:24px 0 8px;font:600 9.5px 'IBM Plex Mono',monospace;letter-spacing:.14em;text-transform:uppercase;color:#7A818B}
.paper table{width:100%;border-collapse:collapse}
.paper thead th{background:#14171C;color:#fff;font:600 9px 'IBM Plex Mono',monospace;letter-spacing:.1em;text-transform:uppercase;text-align:left;padding:8px 8px}
.paper td{padding:11px 8px;border-bottom:1px solid #E3E5E8;vertical-align:middle;font-size:11.5px}
.paper th.r,.paper td.r{text-align:right;white-space:nowrap}
.paper td img{width:34px;height:42px;object-fit:contain;background:#F3F4F6;display:block}
.paper td .sm{color:#7A818B;font-size:10.5px}
.p-foot{display:grid;grid-template-columns:1fr 250px;gap:16px;margin-top:22px;align-items:start}
.p-tot{border:1px solid #14171C}
.p-tot div{display:flex;justify-content:space-between;padding:6px 11px;font-size:12px}
.p-tot .g{background:#14171C;color:#fff;font-weight:800;font-size:15px;padding:9px 11px}
.p-sum{font-size:11.5px;color:#555C66}
.p-sum b{color:#14171C}
.p-line{margin-top:auto;padding-top:9px;font-size:9.5px;line-height:1.5;color:#555C66;border-top:1px solid #D5D8DC}
.p-line+.p-line{margin-top:0;padding-top:2px;border-top:0}
.p-line b{color:#14171C}
.p-line+.p-legal{margin-top:8px}
.cbx{display:inline-block;width:9px;height:9px;border:1.3px solid #14171C;vertical-align:-1px;margin:0 3px 0 2px;position:relative}
.cbx.on:after{content:'';position:absolute;left:1.5px;top:-3px;width:3px;height:7px;border:solid #14171C;border-width:0 1.6px 1.6px 0;transform:rotate(40deg)}
.p-cond{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:4px}
.chk{display:flex;gap:8px;align-items:flex-start;margin:4px 0;font-size:11.5px}
.chk i{flex:none;width:13px;height:13px;border:1.5px solid #14171C;margin-top:1px;position:relative}
.chk.on i:after{content:'';position:absolute;left:2px;top:-2px;width:5px;height:10px;border:solid #14171C;border-width:0 2px 2px 0;transform:rotate(40deg)}
.chk.off{color:#7A818B}.chk.off i{border-color:#B9BEC5}
.p-sign{margin-top:26px;display:grid;grid-template-columns:1fr 1fr;gap:12px}
.p-sign div{border:1px dashed #9AA0A8;height:26mm;padding:8px 11px;font-size:10px;color:#7A818B}
.p-legal{margin-top:auto;padding-top:10px;border-top:1px solid #D5D8DC;font-size:9.5px;color:#7A818B;line-height:1.5;display:flex;justify-content:space-between;gap:16px}
.pw{padding-top:4px}
.late{color:#B45309!important;font-weight:600}
@page{size:A4 portrait;margin:13mm 0 15mm;@bottom-right{content:"Page " counter(page) " / " counter(pages);font:500 9px 'IBM Plex Mono',monospace;color:#7A818B;margin-right:13mm}}
@page :first{margin-top:0}
@media print{
 .printonly{display:block!important}
 body,body.doc{background:#fff}
 .m-hdr,.top,.testbar,.steps,.noprint{display:none!important}
 .wrap,body.doc .wrap{padding:0!important;max-width:none}
 .paper{display:block;box-shadow:none;zoom:1!important;width:210mm;min-height:0;height:auto;overflow:visible;padding:0 13mm}
 .p-band{margin:0 -13mm 12px;padding:8mm 13mm}
 .pw{padding:0}
 html,body{height:auto}
 .paper thead{display:table-header-group}
 .paper tr,.p-card,.p-foot,.p-sign,.p-line,.p-legal{break-inside:avoid;page-break-inside:avoid}
 .p-line{margin-top:0}
 .p-legal{margin-top:10px}
 .p-sign{margin-top:12px}
 .p-sign div{height:21mm}
 .p-legal{margin-top:6px;padding-top:6px}
 .paper .wm{position:fixed}
 .paper td{padding:7px 8px}
}
`;
