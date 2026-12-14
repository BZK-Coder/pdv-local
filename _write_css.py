import pathlib

css = """/* PDV Local - clone visual do Nex */
:root{
 --azul:#0098f9;--azul-hover:#007fd1;--borda:#dbdbdb;--hover-linha:#f0f9ff;
 --texto:#000;--texto-sec:#6f6f6f;--cabecalho-col:#888787;--vermelho:#d8162e;
 --financeiro:rgba(247,247,176,.35);--bg:#f5f6f8;--sidebar-w:132px;
 --titlebar-h:34px;--radius:4px;--verde:#2ecc71;--amarelo:#f39c12;
}
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%}
body{font-family:Inter,-apple-system,Segoe UI,Roboto,sans-serif;font-size:13px;color:var(--texto);background:var(--bg);overflow:hidden;user-select:none}
button{font-family:inherit;cursor:pointer;border:none;background:none}
input,select,textarea{font-family:inherit;font-size:13px;outline:none}
kbd{font-family:inherit;font-size:11px;background:#eef0f2;border:1px solid #d6d9dc;border-bottom-width:2px;border-radius:3px;padding:0 5px;color:#555}
.num{text-align:right;font-variant-numeric:tabular-nums}
.neg{color:var(--vermelho)}.fin{background:var(--financeiro)}
.text-sec{color:var(--texto-sec);font-size:12px}
.spacer{flex:1}
.empty-grid{text-align:center;color:var(--texto-sec);padding:40px 20px;font-size:14px}
.row-action{color:var(--azul);cursor:pointer;font-weight:600;font-size:12px}
.row-action:hover{text-decoration:underline}
.avatar{display:inline-flex;align-items:center;justify-content:center;width:26px;height:26px;border-radius:50%;color:#fff;font-weight:600;font-size:11px;margin-right:6px;vertical-align:middle}
.title-bar{height:var(--titlebar-h);background:#fff;border-bottom:1px solid var(--borda);display:flex;align-items:center;justify-content:space-between;-webkit-app-region:drag;padding:0 0 0 12px}
.brand-name{font-weight:700;font-size:14px;color:var(--azul);letter-spacing:.2px}
.title-bar-right{display:flex;-webkit-app-region:no-drag}
.title-btn{width:46px;height:var(--titlebar-h);font-size:13px;color:#444;display:flex;align-items:center;justify-content:center}
.title-btn:hover{background:#eee}
.title-btn.close:hover{background:var(--vermelho);color:#fff}
.app-container{display:flex;height:calc(100vh - var(--titlebar-h))}
.sidebar{width:var(--sidebar-w);background:#fff;border-right:1px solid var(--borda);display:flex;flex-direction:column;flex-shrink:0}
.hamburger{height:42px;font-size:18px;color:#333;border-bottom:1px solid var(--borda)}
.hamburger:hover{background:var(--hover-linha)}
.menu{list-style:none;flex:1;overflow-y:auto;padding:6px 0}
.menu li a{display:flex;align-items:center;gap:8px;padding:9px 14px;color:#333;text-decoration:none;font-size:13px;border-left:3px solid transparent}
.menu li a .icon{font-size:15px;width:18px;text-align:center}
.menu li a:hover{background:var(--hover-linha)}
.menu li.active a{border-left-color:var(--azul);background:var(--hover-linha);font-weight:600;color:#000}
.sidebar-footer{border-top:1px solid var(--borda);padding:6px 0}
.sidebar-footer a{display:flex;align-items:center;gap:8px;padding:8px 14px;color:var(--texto-sec);text-decoration:none;font-size:12px}
.sidebar-footer a:hover{background:var(--hover-linha);color:#333}
.main-content{flex:1;display:flex;flex-direction:column;min-width:0;background:var(--bg)}
.top-header{height:46px;background:#fff;border-bottom:1px solid var(--borda);display:flex;align-items:center;justify-content:flex-end;gap:10px;padding:0 14px;flex-shrink:0}
.header-btn{width:30px;height:30px;border-radius:var(--radius);color:#555;font-size:15px;display:flex;align-items:center;justify-content:center}
.header-btn:hover{background:#eef0f2}
.plan-badge{font-size:12px;color:var(--texto-sec);background:#f0f1f3;padding:5px 10px;border-radius:20px}
.user-avatar{width:30px;height:30px;border-radius:50%;background:var(--azul);color:#fff;display:flex;align-items:center;justify-content:center;font-weight:600;font-size:13px}
.page-body{flex:1;overflow:auto;padding:18px 22px;display:flex;flex-direction:column}
.page-title{font-size:20px;font-weight:600;margin-bottom:14px}
.btn-primary{background:var(--azul);color:#fff;padding:9px 18px;border-radius:var(--radius);font-weight:600;font-size:13px}
.btn-primary:hover{background:var(--azul-hover)}
.btn-primary:disabled{background:#c7cdd2;cursor:not-allowed}
.btn-cancel{background:#fff;color:#555;border:1px solid var(--borda);padding:9px 18px;border-radius:var(--radius);font-weight:600;font-size:13px}
.btn-cancel:hover{background:#f3f4f5}
.btn-concluir{background:var(--azul);color:#fff;padding:12px 28px;border-radius:var(--radius);font-weight:700;font-size:14px;letter-spacing:.3px}
.btn-concluir:hover{background:var(--azul-hover)}
.btn-concluir:disabled{background:#c7cdd2;cursor:not-allowed}
.toolbar{display:flex;gap:8px;align-items:center;margin-bottom:12px;flex-wrap:wrap}
.search-input{border:1px solid var(--borda);border-radius:var(--radius);padding:7px 10px;width:240px}
.search-input:focus{border-color:var(--azul)}
.tabs{display:flex;gap:0;border-bottom:2px solid var(--borda);margin-bottom:14px}
.tab{padding:9px 20px;font-size:13px;color:var(--texto-sec);border-bottom:2px solid transparent;margin-bottom:-2px;cursor:pointer;font-weight:500}
.tab:hover{color:#333}
.tab.active{color:var(--azul);border-bottom-color:var(--azul);font-weight:600}
.grid-wrap{background:#fff;border:1px solid var(--borda);border-radius:var(--radius);overflow:auto;flex:1}
.data-table{width:100%;border-collapse:collapse}
.data-table th{position:sticky;top:0;background:#fafbfc;text-align:left;font-size:11px;color:var(--cabecalho-col);font-weight:600;padding:9px 12px;border-bottom:1px solid var(--borda);white-space:nowrap;text-transform:uppercase;letter-spacing:.3px}
.data-table td{padding:9px 12px;border-bottom:1px solid #f0f1f2;font-size:13px;vertical-align:middle}
.data-table tr:hover td{background:var(--hover-linha)}
.data-table tfoot td{font-weight:700;background:#fafbfc;border-top:2px solid var(--borda)}
.cards-row{display:flex;gap:16px;flex-wrap:wrap}
.card{background:#fff;border:1px solid var(--borda);border-radius:var(--radius);padding:18px;flex:1;min-width:260px}
.card h4{font-size:14px;font-weight:600;margin-bottom:12px;color:#333}
.card .line{display:flex;justify-content:space-between;padding:6px 0;font-size:13px;border-bottom:1px solid #f5f5f5}
.card .line:last-child{border-bottom:none}
.card .big{font-size:18px;font-weight:700;color:var(--azul)}
.kpi-row{display:flex;gap:14px;margin-bottom:18px;flex-wrap:wrap}
.kpi{background:#fff;border:1px solid var(--borda);border-radius:var(--radius);padding:16px 20px;flex:1;min-width:160px}
.kpi-label{font-size:11px;color:var(--texto-sec);text-transform:uppercase;letter-spacing:.4px;font-weight:600;margin-bottom:6px}
.kpi-value{font-size:22px;font-weight:700;color:#333}
.chart-bars{display:flex;align-items:flex-end;gap:6px;height:140px;background:#fff;border:1px solid var(--borda);border-radius:var(--radius);padding:12px 10px 28px;margin-bottom:16px;position:relative}
.bar{flex:1;background:var(--azul);border-radius:3px 3px 0 0;min-width:18px;position:relative;transition:height .3s}
.bar span{position:absolute;bottom:-20px;left:50%;transform:translateX(-50%);font-size:10px;color:var(--texto-sec);white-space:nowrap}
.bar:hover{background:var(--azul-hover)}
.modal-overlay{position:fixed;inset:0;background:rgba(0,0,0,.35);display:flex;align-items:center;justify-content:center;z-index:100}
.modal{background:#fff;border-radius:8px;padding:24px;width:400px;max-width:90vw;max-height:90vh;overflow-y:auto;box-shadow:0 12px 40px rgba(0,0,0,.18)}
.modal h3{font-size:16px;font-weight:700;margin-bottom:16px}
.modal-input{width:100%;border:1px solid var(--borda);border-radius:var(--radius);padding:10px 12px;font-size:16px;font-weight:600}
.modal-actions{display:flex;gap:8px;justify-content:flex-end;margin-top:18px}
.form-row{margin-bottom:12px}
.form-row label{display:block;font-size:12px;font-weight:600;color:var(--texto-sec);margin-bottom:4px}
.form-row input,.form-row select,.form-row textarea{width:100%;border:1px solid var(--borda);border-radius:var(--radius);padding:8px 10px}
.form-row input:focus,.form-row select:focus,.form-row textarea:focus{border-color:var(--azul)}
.form-grid{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.toast{position:fixed;bottom:24px;right:24px;background:#333;color:#fff;padding:12px 22px;border-radius:6px;font-size:13px;font-weight:500;opacity:0;transform:translateY(10px);transition:all .25s;z-index:200;pointer-events:none}
.toast.show{opacity:1;transform:translateY(0)}

/* VENDA tema Padrao */
.venda-container{flex:1;display:flex;flex-direction:column;padding:16px 20px 0;min-height:0}
.venda-container .page-title{margin-bottom:8px}
.venda-actions{display:flex;gap:8px;margin-bottom:10px;flex-wrap:wrap}
.venda-action-btn{display:flex;align-items:center;gap:6px;padding:8px 14px;background:#fff;border:1px solid var(--borda);border-radius:var(--radius);font-size:12px;font-weight:600;color:#333;white-space:nowrap}
.venda-action-btn:hover{border-color:var(--azul);color:var(--azul);background:var(--hover-linha)}
.venda-action-btn kbd{font-size:10px;margin-left:2px}
.venda-action-btn.primary{background:var(--azul);color:#fff;border-color:var(--azul)}
.venda-action-btn.primary:hover{background:var(--azul-hover)}
.venda-action-btn.primary kbd{background:rgba(255,255,255,.25);border-color:rgba(255,255,255,.4);color:#fff}
.venda-tabs{display:flex;gap:0;border-bottom:1px solid var(--borda);margin-bottom:10px}
.venda-tab{padding:8px 18px;font-size:13px;color:var(--texto-sec);border-bottom:2px solid transparent;cursor:pointer;font-weight:500}
.venda-tab:hover{color:#333}
.venda-tab.active{color:var(--azul);border-bottom-color:var(--azul);font-weight:600}
.search-section{display:flex;gap:10px;align-items:center;margin-bottom:10px;position:relative}
.search-pill{flex:1;display:flex;align-items:center;gap:8px;background:#fff;border:1.5px solid var(--borda);border-radius:24px;padding:8px 16px;max-width:640px}
.search-pill:focus-within{border-color:var(--azul);box-shadow:0 0 0 3px rgba(0,152,249,.12)}
.search-pill .search-icon{color:var(--texto-sec);font-size:15px}
.search-pill input{flex:1;border:none;font-size:14px;background:transparent}
.search-pill .search-chevron{color:var(--texto-sec)}
.quantidade-pill{display:flex;align-items:center;gap:6px;background:#fff;border:1.5px solid var(--borda);border-radius:24px;padding:7px 14px;font-size:13px;color:var(--texto-sec)}
.quantidade-pill input{width:46px;border:none;text-align:center;font-size:13px;font-weight:600;color:#000}
.search-dropdown{position:absolute;z-index:50;background:#fff;border:1px solid var(--borda);border-radius:var(--radius);box-shadow:0 8px 24px rgba(0,0,0,.14);margin-top:2px;max-width:640px;width:640px;max-height:340px;overflow:auto;top:100%;left:0}
.dropdown-table{width:100%;border-collapse:collapse}
.dropdown-table th{position:sticky;top:0;background:#fafbfc;text-align:left;font-size:11px;color:var(--cabecalho-col);font-weight:600;padding:8px