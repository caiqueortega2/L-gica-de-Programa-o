import tkinter as tk
from tkinter import scrolledtext, messagebox, ttk
import socket
import threading
import queue
import time

# --- Lista de Subdomínios (mesma de antes) ---
COMMON_SUBDOMAINS = [
    "www", "mail", "ftp", "localhost", "webmail", "smtp", "pop", "ns1", "ns2", "ns3", "ns4",
    "admin", "administrator", "adm", "test", "dev", "development", "stage", "staging", "sandbox",
    "prod", "production", "backup", "sql", "mysql", "db", "database", "oracle", "access",
    "owa", "exchange", "m", "mobile", "mobi", "api", "intranet", "internal", "secure", "ssl",
    "vpn", "portal", "remote", "support", "help", "helpdesk", "tickets", "status", "stats",
    "metrics", "monitor", "nagios", "zabbix", "grafana", "prometheus", "log", "logs", "syslog",
    "cpanel", "whm", "plesk", "directadmin", "webdisk", "autodiscover", "autoconfig", "imap",
    "pop3", "smtp2", "mail2", "relay", "lists", "listserv", "app", "apps", "my", "myaccount",
    "accounts", "account", "login", "signin", "signon", "auth", "sso", "oauth", "saml",
    "register", "signup", "subscribe", "unsubscribe", "password", "forgot", "reset", "shop",
    "store", "ecommerce", "cart", "checkout", "payment", "billing", "invoice", "client",
    "clients", "customer", "users", "partners", "affiliates", "resellers", "community", "forum",
    "blog", "news", "wordpress", "wp", "cms", "drupal", "joomla", "moodle", "elearning", "learn",
    "lms", "wiki", "docs", "documentation", "developer", "developers", "git", "gitlab", "github",
    "svn", "jenkins", "ci", "cd", "deploy", "build", "nexus", "artifactory", "docker", "k8s",
    "kubernetes", "dashboard", "cloud", "aws", "azure", "gcp", "cdn", "content", "static",
    "assets", "files", "download", "upload", "images", "img", "media", "video", "audio", "chat",
    "conference", "voip", "sip", "asterisk", "erp", "crm", "hr", "recruitment", "jobs", "careers",
    "about", "contact", "info", "investors", "ir", "press", "legal", "privacy", "terms", "alpha",
    "beta", "demo", "example", "go", "gov", "ldap", "legacy", "manage", "mgmt", "new", "old",
    "origin", "owa", "proxy", "public", "private", "radio", "router", "search", "server", "service",
    "services", "smtp", "survey", "uat", "update", "updates", "v", "videos", "web", "webservice",
    "work", "xml", "devops", "sysadmin", "it", "support", "finance", "financeiro", "contabilidade",
    "marketing", "sales", "vendas", "compras", "reports", "relatorios", "bi", "analytics", "data",
    "storage", "archive", "meeting", "webex", "zoom", "teams", "calendar", "schedule", "booking",
    "firewall", "gateway", "gw", "router", "switch", "nas", "fileserver", "print", "printer",
    "radius", "noc", "soc", "siem", "ids", "ips", "honeypot", "testphp", "teste", "homolog",
    "homologacao", "desenv", "producao", "sistema", "sistemas", "externo", "interno", "corp",
    "corporate", "office", "staff", "employee", "extranet", "sharepoint", "confluence", "jira",
    "trello", "slack", "mattermost", "rocketchat", "aluno", "professor", "ead", "secretaria",
    "academico", "biblioteca", "campus", "preprod", "qa", "quality", "lab", "laboratorio",
    "websvn", "pma", "phpmyadmin", "sqladmin", "pgadmin", "sqlweb", "mssql", "webftp", "ws",
    "www-test", "www-dev", "www-stage", "ww1", "www2", "www3"
]

# --- Cores Dark Theme ---
BG_COLOR = "#2E2E2E"
FG_COLOR = "#EAEAEA"
ENTRY_BG_COLOR = "#3C3C3C"
BUTTON_BG_COLOR = "#5A5A5A"
BUTTON_ACTIVE_BG_COLOR = "#6A6A6A"
BUTTON_DISABLED_BG_COLOR = "#4A4A4A" # Cor para botão desabilitado
TEXT_AREA_BG = "#1E1E1E"
PROGRESS_TROUGH = "#3C3C3C"
PROGRESS_BAR_COLOR = "#4CAF50" # Verde para contraste

class SubdomainScannerApp:
    def __init__(self, master):
        self.master = master
        master.title("PySilentt Scanner")
        master.geometry("650x500") # Aumentei um pouco
        master.configure(bg=BG_COLOR) # Cor de fundo da janela principal

        # --- Configuração de Estilo (Dark Theme) ---
        self.style = ttk.Style()
        self.style.theme_use('clam') # Base theme

        # Configurações gerais
        self.style.configure('.', background=BG_COLOR, foreground=FG_COLOR, fieldbackground=ENTRY_BG_COLOR)
        self.style.map('.', background=[('disabled', BG_COLOR)], foreground=[('disabled', 'gray')])

        # Estilo para Frames
        self.style.configure('TFrame', background=BG_COLOR)

        # Estilo para Labels
        self.style.configure('TLabel', background=BG_COLOR, foreground=FG_COLOR, padding=5)

        # Estilo para Entry (Campo de texto)
        self.style.configure('TEntry', foreground=FG_COLOR, insertcolor=FG_COLOR) # Cor do cursor
        self.style.map('TEntry', fieldbackground=[('!focus', ENTRY_BG_COLOR)], # Cor de fundo normal
                                 foreground=[('disabled', 'gray')])

        # Estilo para Button
        self.style.configure('TButton', background=BUTTON_BG_COLOR, foreground=FG_COLOR, padding=6, relief=tk.FLAT)
        self.style.map('TButton',
            background=[('pressed', BUTTON_ACTIVE_BG_COLOR), # Pressionado
                        ('active', BUTTON_BG_COLOR),       # Hover
                        ('disabled', BUTTON_DISABLED_BG_COLOR)], # Desabilitado
            foreground=[('disabled', 'gray')])

        # Estilo para Progressbar
        self.style.configure("Horizontal.TProgressbar",
                             troughcolor=PROGRESS_TROUGH,
                             background=PROGRESS_BAR_COLOR, # Cor da barra
                             bordercolor=BG_COLOR, lightcolor=BG_COLOR, darkcolor=BG_COLOR)

        # --- Widgets da Interface ---
        # Frame principal
        self.main_frame = ttk.Frame(master, style='TFrame')
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)

        # Input de domínio
        self.domain_frame = ttk.Frame(self.main_frame, style='TFrame')
        self.domain_frame.pack(fill=tk.X, pady=(0, 15))
        self.domain_label = ttk.Label(self.domain_frame, text="Domínio Alvo:", style='TLabel')
        self.domain_label.pack(side=tk.LEFT, padx=(0, 10))
        self.domain_entry = ttk.Entry(self.domain_frame, width=45, style='TEntry')
        self.domain_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        # self.domain_entry.insert(0, "") # <--- CAMPO VAZIO POR PADRÃO

        # Botão de Scan
        self.scan_button = ttk.Button(self.main_frame, text="Iniciar Scan", command=self.start_scan_thread, style='TButton')
        self.scan_button.pack(pady=10)

        # Área de resultados
        self.results_label = ttk.Label(self.main_frame, text="Resultados Encontrados:", style='TLabel')
        self.results_label.pack(anchor=tk.W)
        self.results_text = scrolledtext.ScrolledText(
            self.main_frame, width=75, height=18, wrap=tk.WORD, state=tk.DISABLED,
            bg=TEXT_AREA_BG, fg=FG_COLOR, # Cores manuais para ScrolledText
            relief=tk.FLAT, bd=2, # Borda sutil
            insertbackground=FG_COLOR # Cor do cursor se editável
        )
        self.results_text.pack(pady=(5, 10), fill=tk.BOTH, expand=True)

        # Barra de progresso e Status
        self.progress_frame = ttk.Frame(self.main_frame, style='TFrame')
        self.progress_frame.pack(fill=tk.X)
        self.status_label = ttk.Label(self.progress_frame, text="Pronto.", style='TLabel', anchor=tk.W)
        self.status_label.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        self.progress_bar = ttk.Progressbar(self.progress_frame, orient='horizontal', length=200, mode='determinate', style="Horizontal.TProgressbar")
        self.progress_bar.pack(side=tk.RIGHT)

        # --- Variáveis de Controle ---
        self.result_queue = queue.Queue()
        self.scan_thread = None
        self.running = False

    def update_status(self, message):
         self.status_label.config(text=message)

    def add_result_to_gui(self, subdomain, ip):
        self.results_text.config(state=tk.NORMAL)
        # Usando fonte monoespaçada para alinhar melhor
        self.results_text.insert(tk.END, f"{subdomain:<45} : {ip}\n", "mono")
        self.results_text.tag_config("mono", font=("monospace", 10)) # Ou outra fonte mono
        self.results_text.config(state=tk.DISABLED)
        self.results_text.see(tk.END)

    def clear_results(self):
        self.results_text.config(state=tk.NORMAL)
        self.results_text.delete('1.0', tk.END)
        self.results_text.config(state=tk.DISABLED)

    def start_scan_thread(self):
        if self.running:
            messagebox.showwarning("Aviso", "Scan já está em andamento.", parent=self.master)
            return

        domain = self.domain_entry.get().strip().lower()
        if not domain:
            messagebox.showerror("Erro", "Por favor, insira um nome de domínio.", parent=self.master)
            return
        if ' ' in domain or domain.startswith(('http:', 'https:')) or '.' not in domain:
             messagebox.showerror("Erro", f"Formato de domínio inválido: {domain}\nUse algo como 'exemplo.com.br'", parent=self.master)
             return

        self.clear_results()
        self.update_status(f"Iniciando scan para {domain}...")
        self.scan_button.config(state=tk.DISABLED) # Desabilita com estilo ttk
        self.running = True
        self.progress_bar['value'] = 0
        self.progress_bar['maximum'] = len(COMMON_SUBDOMAINS)

        self.scan_thread = threading.Thread(target=self.scan_subdomains_worker, args=(domain,), daemon=True)
        self.scan_thread.start()
        self.master.after(100, self.process_queue)

    def scan_subdomains_worker(self, base_domain):
        found_count = 0
        processed_count = 0
        for sub in COMMON_SUBDOMAINS:
            target = f"{sub}.{base_domain}"
            try:
                addr_info = socket.getaddrinfo(target, None, socket.AF_INET)
                ip_address = addr_info[0][4][0]
                self.result_queue.put(("result", target, ip_address))
                found_count += 1
            except socket.gaierror:
                pass # Normal, não encontrado
            except Exception as e:
                # print(f"Erro resolvendo {target}: {e}") # Debug
                pass
            finally:
                processed_count += 1
                self.result_queue.put(("progress", processed_count))
        self.result_queue.put(("done", found_count))

    def process_queue(self):
        try:
            while True:
                message = self.result_queue.get_nowait()
                msg_type = message[0]

                if msg_type == "result":
                    _, subdomain, ip = message
                    self.add_result_to_gui(subdomain, ip)
                elif msg_type == "progress":
                    count = message[1]
                    self.progress_bar['value'] = count
                    # Atualiza status com porcentagem (opcional)
                    percent = int((count / self.progress_bar['maximum']) * 100)
                    self.update_status(f"Scan em progresso... ({percent}%)")
                elif msg_type == "done":
                    count = message[1]
                    self.update_status(f"Scan concluído. {count} subdomínios encontrados.")
                    self.scan_button.config(state=tk.NORMAL) # Habilita com estilo ttk
                    self.running = False
                    self.progress_bar['value'] = self.progress_bar['maximum']
                    return
        except queue.Empty:
             if self.running:
                 self.master.after(100, self.process_queue)

# --- Ponto de Entrada Principal ---
if __name__ == "__main__":
    try:
        root = tk.Tk()
    except tk.TclError:
        print("Erro: Módulo Tkinter não encontrado ou não pode inicializar.")
        print("No Debian/Ubuntu, tente instalar com: sudo apt update && sudo apt install python3-tk")
        exit(1)

    app = SubdomainScannerApp(root)
    root.mainloop()