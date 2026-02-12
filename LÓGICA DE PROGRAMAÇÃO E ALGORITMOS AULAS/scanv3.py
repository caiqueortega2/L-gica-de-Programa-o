import tkinter as tk
from tkinter import scrolledtext, messagebox, ttk
import socket
import threading
import queue
import time

# --- Lista de Subdomínios ---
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
BUTTON_DISABLED_BG_COLOR = "#4A4A4A"
TEXT_AREA_BG = "#1E1E1E"
PROGRESS_TROUGH = "#3C3C3C"
PROGRESS_BAR_COLOR = "#4CAF50" # Verde

class SubdomainScannerApp:
    def __init__(self, master):
        self.master = master
        master.title("PySub Scanner v3 (Dark)")
        master.geometry("650x500")
        master.configure(bg=BG_COLOR)

        # --- Configuração de Estilo (Dark Theme) ---
        self.style = ttk.Style()
        self.style.theme_use('clam')
        # [...] Configurações de estilo omitidas para brevidade (são as mesmas da v3)
        self.style.configure('.', background=BG_COLOR, foreground=FG_COLOR, fieldbackground=ENTRY_BG_COLOR)
        self.style.map('.', background=[('disabled', BG_COLOR)], foreground=[('disabled', 'gray')])
        self.style.configure('TFrame', background=BG_COLOR)
        self.style.configure('TLabel', background=BG_COLOR, foreground=FG_COLOR, padding=5)
        self.style.configure('TEntry', foreground=FG_COLOR, insertcolor=FG_COLOR)
        self.style.map('TEntry', fieldbackground=[('!focus', ENTRY_BG_COLOR)], foreground=[('disabled', 'gray')])
        self.style.configure('TButton', background=BUTTON_BG_COLOR, foreground=FG_COLOR, padding=6, relief=tk.FLAT, borderwidth=0)
        self.style.map('TButton',
            background=[('pressed', BUTTON_ACTIVE_BG_COLOR), ('active', BUTTON_BG_COLOR), ('disabled', BUTTON_DISABLED_BG_COLOR)],
            foreground=[('disabled', 'gray')])
        self.style.configure("Horizontal.TProgressbar",
                             troughcolor=PROGRESS_TROUGH,
                             background=PROGRESS_BAR_COLOR,
                             bordercolor=BG_COLOR, lightcolor=BG_COLOR, darkcolor=BG_COLOR)


        # --- Widgets da Interface ---
        self.main_frame = ttk.Frame(master, style='TFrame')
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)

        # Input de domínio e Botão (como antes)
        self.domain_frame = ttk.Frame(self.main_frame, style='TFrame')
        self.domain_frame.pack(fill=tk.X, pady=(0, 15))
        self.domain_label = ttk.Label(self.domain_frame, text="Domínio Alvo:", style='TLabel')
        self.domain_label.pack(side=tk.LEFT, padx=(0, 10))
        self.domain_entry = ttk.Entry(self.domain_frame, width=45, style='TEntry')
        self.domain_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        self.scan_button = ttk.Button(self.main_frame, text="Iniciar Scan", command=self.start_scan_thread, style='TButton')
        self.scan_button.pack(pady=10)

        # Área de resultados (como antes)
        self.results_label = ttk.Label(self.main_frame, text="Resultados Encontrados:", style='TLabel')
        self.results_label.pack(anchor=tk.W)
        self.results_text = scrolledtext.ScrolledText(
            self.main_frame, width=75, height=18, wrap=tk.WORD, state=tk.DISABLED,
            bg=TEXT_AREA_BG, fg=FG_COLOR, relief=tk.FLAT, bd=2, insertbackground=FG_COLOR
        )
        self.results_text.pack(pady=(5, 10), fill=tk.BOTH, expand=True) # expand=True faz esta área crescer
        self.results_text.tag_config("mono", font=("monospace", 10))

        # --- BARRA DE PROGRESSO ---
        # ELA É ADICIONADA AQUI, ABAIXO DA ÁREA DE RESULTADOS
        self.progress_bar = ttk.Progressbar(self.main_frame, orient='horizontal', length=300, mode='determinate', style="Horizontal.TProgressbar")
        self.progress_bar.pack(fill=tk.X, pady=(5, 5))

        # --- TEXTO DE STATUS ---
        # ELE É ADICIONADO AQUI, ABAIXO DA BARRA DE PROGRESSO
        # É AQUI QUE APARECE "Scan concluído..."
        self.status_label = ttk.Label(self.main_frame, text="Pronto.", style='TLabel', anchor=tk.W)
        self.status_label.pack(fill=tk.X, pady=(5, 0))

        # --- Variáveis de Controle ---
        self.result_queue = queue.Queue()
        self.scan_thread = None
        self.running = False

    # --- Métodos (update_status, add_result_to_gui, clear_results) ---
    def update_status(self, message):
         # Atualiza o texto que aparece ABAIXO da barra de progresso
         self.status_label.config(text=message)

    def add_result_to_gui(self, subdomain, ip):
        # Adiciona resultados na área de texto grande
        self.results_text.config(state=tk.NORMAL)
        self.results_text.insert(tk.END, f"{subdomain:<45} : {ip}\n", "mono")
        self.results_text.config(state=tk.DISABLED)
        self.results_text.see(tk.END)

    def clear_results(self):
        # Limpa a área de texto grande
        self.results_text.config(state=tk.NORMAL)
        self.results_text.delete('1.0', tk.END)
        self.results_text.config(state=tk.DISABLED)

    # --- Método start_scan_thread ---
    def start_scan_thread(self):
        # [...] Validações omitidas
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
        self.scan_button.config(state=tk.DISABLED)
        self.running = True
        self.progress_bar['value'] = 0
        self.progress_bar['maximum'] = len(COMMON_SUBDOMAINS) # Define o 100% da barra

        self.scan_thread = threading.Thread(target=self.scan_subdomains_worker, args=(domain,), daemon=True)
        self.scan_thread.start()
        self.master.after(100, self.process_queue)

    # --- Método scan_subdomains_worker (Thread) ---
    def scan_subdomains_worker(self, base_domain):
        # [...] Lógica de scan omitida (é a mesma da v3)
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
                pass
            except Exception as e:
                pass
            finally:
                processed_count += 1
                # Envia a contagem para atualizar a barra
                self.result_queue.put(("progress", processed_count))
        # Envia sinal de conclusão
        self.result_queue.put(("done", found_count))


    # --- Método process_queue (Atualiza a interface) ---
    def process_queue(self):
        try:
            while True:
                message = self.result_queue.get_nowait()
                msg_type = message[0]

                if msg_type == "result":
                    _, subdomain, ip = message
                    self.add_result_to_gui(subdomain, ip)
                elif msg_type == "progress":
                    # Atualiza o valor da barra e o texto de status com %
                    count = message[1]
                    self.progress_bar['value'] = count
                    percent = int((count / self.progress_bar['maximum']) * 100) if self.progress_bar['maximum'] > 0 else 0
                    self.update_status(f"Scan em progresso... ({percent}%)")
                elif msg_type == "done":
                    # FIM DO SCAN: Atualiza o status e reabilita o botão
                    count = message[1]
                    # !!! AQUI ATUALIZA PARA "Scan concluído" !!!
                    self.update_status(f"Scan concluído. {count} subdomínios encontrados.")
                    self.scan_button.config(state=tk.NORMAL)
                    self.running = False
                    self.progress_bar['value'] = self.progress_bar['maximum']
                    return # Para de verificar a fila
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