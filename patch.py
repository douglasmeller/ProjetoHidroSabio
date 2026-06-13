import os

with open('HidroSabio_ODS6.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Add Date Field to Form 1
form1_old = '''<div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
                  <div>
                    <label class="block text-xs font-semibold text-slate-600 mb-1" for="env-name">Nome do Ambiente:</label>
                    <input type="text" id="env-name" placeholder="Ex: Lavanderia" required class="w-full text-xs font-semibold bg-slate-50 border border-slate-200 focus:border-blue-500 focus:outline-none p-3 rounded-xl transition" />
                  </div>
                  <div>
                    <label class="block text-xs font-semibold text-slate-600 mb-1" for="env-threshold">Limite Alerta Fixo (Litros/dia):</label>
                    <input type="number" id="env-threshold" placeholder="Ex: 100" min="5" value="100" required class="w-full text-xs font-semibold bg-slate-50 border border-slate-200 focus:border-blue-500 focus:outline-none p-3 rounded-xl transition" />
                  </div>
                </div>'''

form1_new = '''<div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
                  <div>
                    <label class="block text-xs font-semibold text-slate-600 mb-1" for="env-name">Nome do Ambiente:</label>
                    <input type="text" id="env-name" placeholder="Ex: Lavanderia" required class="w-full text-xs font-semibold bg-slate-50 border border-slate-200 focus:border-blue-500 focus:outline-none p-3 rounded-xl transition" />
                  </div>
                  <div>
                    <label class="block text-xs font-semibold text-slate-600 mb-1" for="env-threshold">Volume (Limite Alerta Fixo):</label>
                    <input type="number" id="env-threshold" placeholder="Ex: 100" min="5" value="100" required class="w-full text-xs font-semibold bg-slate-50 border border-slate-200 focus:border-blue-500 focus:outline-none p-3 rounded-xl transition" />
                  </div>
                  <div class="sm:col-span-2">
                    <label class="block text-xs font-semibold text-slate-600 mb-1" for="env-date">Data da Leitura:</label>
                    <input type="date" id="env-date" required class="w-full text-xs font-semibold bg-slate-50 border border-slate-200 focus:border-blue-500 focus:outline-none p-3 rounded-xl transition" />
                  </div>
                </div>'''

content = content.replace(form1_old, form1_new)

# 2. Modify Form 2 buttons
form2_btn_old = '''<button type="button" onclick="definirVolumeSensor(200, this)" class="activity-btn text-[10px] font-bold px-2 py-1.5 rounded-lg border border-slate-250 bg-red-50 text-red-650 hover:bg-red-100 transition cursor-pointer">⚠️ Volume Anômalo (200L)</button>'''
form2_btn_new = '''<button type="button" onclick="simularVazamentoAcao()" class="activity-btn text-[10px] font-bold px-2 py-1.5 rounded-lg border border-slate-250 bg-red-50 text-red-650 hover:bg-red-100 transition cursor-pointer">⚠️ Simular Vazamento</button>'''

content = content.replace(form2_btn_old, form2_btn_new)

form2_submit_old = '''<button type="submit" class="w-full bg-sky-600 hover:bg-sky-700 transition text-white text-xs font-bold p-3 rounded-xl shadow-md cursor-pointer flex items-center justify-center gap-2">
                  <i data-lucide="radio" class="w-4 h-4 animate-pulse"></i> Transmitir Pulso Telemétrico
                </button>'''

form2_submit_new = '''<div class="flex gap-2">
                  <button type="submit" class="flex-1 bg-sky-600 hover:bg-sky-700 transition text-white text-xs font-bold p-3 rounded-xl shadow-md cursor-pointer flex items-center justify-center gap-2">
                    <i data-lucide="radio" class="w-4 h-4 animate-pulse"></i> Transmitir
                  </button>
                  <button type="button" onclick="desfazerAcao()" class="bg-slate-200 hover:bg-slate-300 transition text-slate-700 text-xs font-bold p-3 rounded-xl shadow-md cursor-pointer flex items-center justify-center gap-2">
                    <i data-lucide="undo" class="w-4 h-4"></i> Desfazer
                  </button>
                </div>'''

content = content.replace(form2_submit_old, form2_submit_new)

# 3. Add Pilha class
pilha_class = '''
      class PilhaDesfazer {
        constructor() {
          this.acoes = [];
        }
        push(acao) {
          this.acoes.push(acao);
        }
        pop() {
          if(this.isEmpty()) return null;
          return this.acoes.pop();
        }
        isEmpty() {
          return this.acoes.length === 0;
        }
      }
'''
content = content.replace('class Ambiente {', pilha_class + '\n      class Ambiente {')

# 4. Modify adicionarLeitura to return novaLeitura
adicionar_old = '''        adicionarLeitura(litros, custo) {
          const novaLeitura = {
            data: new Date(),
            litros: Number(litros),
            custo: Number(custo)
          };
          this.historico.push(novaLeitura);
          this.consumoDiario += Number(litros);
        }'''
adicionar_new = '''        adicionarLeitura(litros, custo) {
          const novaLeitura = {
            data: new Date(),
            litros: Number(litros),
            custo: Number(custo)
          };
          this.historico.push(novaLeitura);
          this.consumoDiario += Number(litros);
          return novaLeitura;
        }'''
content = content.replace(adicionar_old, adicionar_new)

# 5. Add pilhaAcoes to SistemaMonitoramento
content = content.replace('this.historicoGeral = [];', 'this.historicoGeral = [];\n          this.pilhaAcoes = new PilhaDesfazer();')

# 6. Update registrarConsumo
reg_old = '''          // Registra a leitura no próprio objeto do ambiente
          ambiente.adicionarLeitura(litros, custo);

          // Cria a entrada de histórico estruturado para a lista consolidada
          const registro = {
            id: 'TEL-' + Math.floor(100000 + Math.random() * 900000),
            data: new Date(),
            ambiente: nomeAmbiente,
            litros: litros,
            custo: custo,
            alertaVazamento: validacao.vazamento,
            detalheAlerta: validacao.motivo
          };

          // Insere na lista organizada (Array)
          this.historicoGeral.push(registro);

          // Se for detectada anomalia, adiciona à fila de alertas FIFO
          if (validacao.vazamento) {
            this.alertasQueue.enqueue({
              id: registro.id,
              ambiente: nomeAmbiente,
              litros: litros,
              motivo: validacao.motivo,
              data: registro.data
            });
          }

          return registro;'''

reg_new = '''          // Registra a leitura no próprio objeto do ambiente
          const novaLeituraRef = ambiente.adicionarLeitura(litros, custo);

          // Cria a entrada de histórico estruturado para a lista consolidada
          const registro = {
            id: 'TEL-' + Math.floor(100000 + Math.random() * 900000),
            data: new Date(),
            ambiente: nomeAmbiente,
            litros: litros,
            custo: custo,
            alertaVazamento: validacao.vazamento,
            detalheAlerta: validacao.motivo
          };

          // Insere na lista organizada (Array)
          this.historicoGeral.push(registro);

          // Se for detectada anomalia, adiciona à fila de alertas FIFO
          if (validacao.vazamento) {
            this.alertasQueue.enqueue({
              id: registro.id,
              ambiente: nomeAmbiente,
              litros: litros,
              motivo: validacao.motivo,
              data: registro.data
            });
          }

          this.pilhaAcoes.push({
            tipo: 'leitura',
            registroId: registro.id,
            ambienteNome: nomeAmbiente,
            litros: litros,
            leituraRef: novaLeituraRef,
            gerouAlerta: validacao.vazamento
          });

          return registro;'''
content = content.replace(reg_old, reg_new)

# 7. Add desfazerAcao and simularVazamentoAcao
new_funcs = '''
      function desfazerAcao() {
        if (sistema.pilhaAcoes.isEmpty()) {
          mostrarToast("Pilha vazia! Nenhuma ação para desfazer.", "info");
          return;
        }
        const acao = sistema.pilhaAcoes.pop();
        if (acao.tipo === 'leitura') {
          // Remove from global history
          sistema.historicoGeral = sistema.historicoGeral.filter(r => r.id !== acao.registroId);
          // Remove from environment
          const ambiente = sistema.ambientes.find(a => a.nome === acao.ambienteNome);
          if (ambiente) {
            ambiente.historico = ambiente.historico.filter(r => r !== acao.leituraRef);
            ambiente.consumoDiario -= acao.litros;
          }
          // Remove from queue if it generated an alert
          if (acao.gerouAlerta) {
            sistema.alertasQueue.itens = sistema.alertasQueue.itens.filter(al => al.id !== acao.registroId);
          }
          mostrarToast("Última leitura desfeita com sucesso!", "success");
          renderizarTelas();
        }
      }

      function simularVazamentoAcao() {
        const selectEnv = document.getElementById('sensor-env-select');
        if (!selectEnv || !selectEnv.value) {
            mostrarToast("Selecione um ambiente para simular vazamento.", "error");
            return;
        }
        // Registra um consumo alto o suficiente para ser anômalo
        document.getElementById('sensor-usage-input').value = 450;
        submeterConsumoSensor();
      }
'''
content = content.replace('function switchView(viewId) {', new_funcs + '\n      function switchView(viewId) {')

# 8. Update submeterNovoAmbiente to also register consumption
sub_old = '''        const sucesso = sistema.adicionarAmbiente(nome, limite);
        if (sucesso) {
          nomeInput.value = "";
          limiteInput.value = "100";
          mostrarToast(`Ambiente "${nome}" cadastrado com sucesso!`, "success");
          
          // Carregar no dropdown do simulador
          popularDropdownAmbientes();
          renderizarTelas();
        } else {'''

sub_new = '''        const sucesso = sistema.adicionarAmbiente(nome, limite);
        if (sucesso) {
          // No roteiro, o usuário registra um consumo junto com a criação do ambiente
          sistema.registrarConsumo(nome, limite);
          
          nomeInput.value = "";
          limiteInput.value = "100";
          mostrarToast(`Ambiente "${nome}" criado e leitura registrada!`, "success");
          
          // Carregar no dropdown do simulador
          popularDropdownAmbientes();
          renderizarTelas();
        } else {'''
content = content.replace(sub_old, sub_new)

# 9. Set default date
onload_old = '''window.addEventListener('DOMContentLoaded', () => {
        // 1. Semear histórico inicial'''
onload_new = '''window.addEventListener('DOMContentLoaded', () => {
        const envDate = document.getElementById('env-date');
        if(envDate) envDate.valueAsDate = new Date();
        // 1. Semear histórico inicial'''
content = content.replace(onload_old, onload_new)

with open('HidroSabio_ODS6.html', 'w', encoding='utf-8') as f:
    f.write(content)

print('Done applying patches!')
