const fs = require('fs');
const html = fs.readFileSync('HidroSabio_ODS6.html', 'utf-8');
const match = html.match(/<script>([\s\S]*?)<\/script>/);

if (match) {
    const scriptContent = match[1];
    const mockDOM = `
        class HTMLElement {
            constructor(id) {
                this.id = id;
                this.value = '100';
                this.innerText = '';
                this.innerHTML = '';
                this.className = '';
                this.classList = {
                    add: () => {},
                    remove: () => {},
                    contains: () => false,
                    toggle: () => {}
                };
                this.options = [];
                this.style = {};
            }
            appendChild() {}
            setAttribute() {}
        }
        const elements = {
            'sensor-env-select': new HTMLElement('sensor-env-select'),
            'filter-env': new HTMLElement('filter-env'),
            'env-name': new HTMLElement('env-name'),
            'env-threshold': new HTMLElement('env-threshold'),
            'env-date': new HTMLElement('env-date'),
            'top-moradores-count': new HTMLElement(),
            'top-alerta-badge': new HTMLElement(),
            'top-alerta-dot': new HTMLElement(),
            'top-alerta-text': new HTMLElement(),
            'val-agua-salva': new HTMLElement(),
            'val-dinheiro-salvo': new HTMLElement(),
            'val-media-snis': new HTMLElement(),
            'perfil-eco-badge': new HTMLElement(),
            'economizometro-card': new HTMLElement(),
            'environments-cards-grid': new HTMLElement(),
            'ambientes-count-badge': new HTMLElement(),
            'toast': new HTMLElement(),
            'toast-message': new HTMLElement(),
            'toast-icon-bg': new HTMLElement(),
            'toast-icon': new HTMLElement()
        };
        const document = {
            getElementById: (id) => elements[id] || new HTMLElement(id),
            querySelectorAll: () => [],
            createElement: () => new HTMLElement()
        };
        const window = { addEventListener: (e, cb) => { if(e==='DOMContentLoaded') cb(); }, innerWidth: 1000 };
        const navigator = { clipboard: { writeText: () => Promise.resolve() } };
        const lucide = { createIcons: () => {} };
        const confirm = () => true;
    `;

    const testExecution = `
        console.log("=== STARTING TEST ===");
        try {
            document.getElementById("env-name").value = "Teste Live";
            document.getElementById("env-threshold").value = "150";
            submeterNovoAmbiente();
            console.log("TEST SUCCESSFUL");
        } catch (e) {
            console.error("ERROR CAUGHT:", e);
        }
    `;

    fs.writeFileSync('node_test.js', mockDOM + scriptContent + testExecution);
    console.log("Test file created.");
}
