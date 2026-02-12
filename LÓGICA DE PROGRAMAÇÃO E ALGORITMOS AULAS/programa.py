import tkinter as tk
from tkinter import scrolledtext, messagebox, ttk
import socket
import threading
import queue
import time

# Lista de subdomínios comuns (mais de 200)
# Fonte: Combinando listas populares (SecLists, etc.) e adicionando alguns comuns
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
    # Você pode adicionar mais se desejar
]

class SubdomainScannerApp:
    def __init__(self, master):
        self.master = master
        master.title("PySub Scanner")
        master.geometry("600x450")

        # Style
        self.style = ttk.Style()
        self.style.theme_use('clam') # 'clam', 'alt', 'default', 'classic'

        # Frame principal
        self.main_frame = ttk.Frame(master, padding="10")
        self.main_frame.pack(fill=tk.BOTH, expand=True)

        # Input de domínio
        self.domain_frame = ttk.Frame(self.main_frame)
        self.domain_frame.pack(fill=tk.X, pady=(0, 10))
        self.domain_label = ttk.Label(self.domain_frame, text="Domínio Alvo:")
        self.domain_label.pack(side=tk.LEFT, padx=(0, 5))
        self.domain_entry = ttk.Entry(self.domain_frame, width=40)
        self.domain_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        self.domain_entry.insert(0, "pichau.com.br") # Exemplo

        # Botão de Scan
        self.scan_button = ttk.Button(self.main_frame, text="Iniciar Scan", command=self.start_scan_thread)
        self.scan_button.pack(pady=5)

        # Área de resultados
        self.results_label = ttk.Label(self.main_frame, text="Resultados Encontrados:")
        self.results_label.pack(anchor=tk.W)
        self.results_text = scrolledtext.ScrolledText(self.main_frame, width=70, height=15, wrap=tk.WORD, state=tk.DISABLED)
        self.results_text.pack(pady=(5, 5), fill=tk.BOTH, expand=True)

        # Barra de progresso e Status
        self.progress_frame = ttk.Frame(self.main_frame)
        self.progress_frame.pack(fill=tk.X)
        self.status_label = ttk.Label(self.progress_frame, text="Pronto.")
        self.status_label.pack(side=tk.LEFT, fill=tk.X, expand=True)
        self.progress_bar = ttk.Progressbar(self.progress_frame, orient='horizontal', length=150, mode='determinate')
        self.progress_bar.pack(side=tk.RIGHT)


        self.result_queue = queue.Queue() # Fila para resultados da thread
        self.scan_thread = None
        self.running = False

    def update_status(self, message):
         self.status_label.config(text=message)

    def add_result_to_gui(self, subdomain, ip):
        self.results_text.config(state=tk.NORMAL)
        self.results_text.insert(tk.END, f"{subdomain:<40} : {ip}\n") # Ajusta o espaçamento
        self.results_text.config(state=tk.DISABLED)
        self.results_text.see(tk.END) # Auto-scroll

    def clear_results(self):
        self.results_text.config(state=tk.NORMAL)
        self.results_text.delete('1.0', tk.END)
        self.results_text.config(state=tk.DISABLED)

    def start_scan_thread(self):
        if self.running:
            messagebox.showwarning("Aviso", "Scan já está em andamento.")
            return

        domain = self.domain_entry.get().strip().lower()
        if not domain:
            messagebox.showerror("Erro", "Por favor, insira um nome de domínio.")
            return
        # Validação básica (evitar http/https, espaços, garantir pelo menos um ponto)
        if ' ' in domain or domain.startswith(('http:', 'https:')) or '.' not in domain:
             messagebox.showerror("Erro", f"Formato de domínio inválido: {domain}\nUse algo como 'exemplo.com.br'")
             return

        self.clear_results()
        self.update_status(f"Iniciando scan para {domain}...")
        self.scan_button.config(state=tk.DISABLED)
        self.running = True
        self.progress_bar['value'] = 0
        self.progress_bar['maximum'] = len(COMMON_SUBDOMAINS)

        # Iniciar a thread de scan
        self.scan_thread = threading.Thread(target=self.scan_subdomains_worker, args=(domain,), daemon=True)
        self.scan_thread.start()

        # Iniciar o processamento da fila de resultados
        self.master.after(100, self.process_queue)

    def scan_subdomains_worker(self, base_domain):
        """Função que executa na thread separada."""
        found_count = 0
        processed_count = 0
        # socket.setdefaulttimeout(1) # Define um timeout curto para resoluções DNS

        for sub in COMMON_SUBDOMAINS:
            target = f"{sub}.{base_domain}"
            try:
                # getaddrinfo é mais moderno e flexível (retorna IPv4 e IPv6)
                # Pegamos apenas o primeiro resultado IPv4 por simplicidade
                addr_info = socket.getaddrinfo(target, None, socket.AF_INET)
                ip_address = addr_info[0][4][0] # Extrai o IP do primeiro resultado AF_INET

                # Envia resultado para a fila
                self.result_queue.put(("result", target, ip_address))
                found_count += 1
            except socket.gaierror:
                # Subdomínio não existe ou não resolveu (comum, esperado)
                pass
            except Exception as e:
                # Outros erros (problema de rede, etc.) - opcionalmente logar
                # print(f"Erro resolvendo {target}: {e}")
                pass
            finally:
                processed_count += 1
                # Envia progresso para a fila
                self.result_queue.put(("progress", processed_count))

        # Envia sinal de conclusão
        self.result_queue.put(("done", found_count))

    def process_queue(self):
        """Processa mensagens da fila na thread principal (GUI)."""
        try:
            while True: # Processa todas as mensagens pendentes
                message = self.result_queue.get_nowait()
                msg_type = message[0]

                if msg_type == "result":
                    _, subdomain, ip = message
                    self.add_result_to_gui(subdomain, ip)
                elif msg_type == "progress":
                    count = message[1]
                    self.progress_bar['value'] = count
                elif msg_type == "done":
                    count = message[1]
                    self.update_status(f"Scan concluído. {count} subdomínios encontrados.")
                    self.scan_button.config(state=tk.NORMAL)
                    self.running = False
                    self.progress_bar['value'] = self.progress_bar['maximum'] # Garante 100%
                    return # Para de verificar a fila

        except queue.Empty:
             # Fila vazia, verifica de novo depois se ainda estiver rodando
             if self.running:
                 self.master.after(100, self.process_queue)

# --- Ponto de Entrada Principal ---
if __name__ == "__main__":
    # Verifica se o módulo tkinter está disponível
    try:
        root = tk.Tk()
    except tk.TclError:
        print("Erro: Módulo Tkinter não encontrado ou não pode inicializar.")
        print("No Debian/Ubuntu, tente instalar com: sudo apt update && sudo apt install python3-tk")
        exit(1)

    app = SubdomainScannerApp(root)
    root.mainloop()