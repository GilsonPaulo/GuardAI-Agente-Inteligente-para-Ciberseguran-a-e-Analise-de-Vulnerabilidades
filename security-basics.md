# Fundamentos de Segurança da Informação

Arquivo de conhecimento do agente: conceitos básicos que sustentam a análise
de vulnerabilidades. O agente deve usar estes conceitos para explicar, não
para decorar — sempre ligando a teoria ao caso concreto que está analisando.

## Conceitos centrais

### Vulnerabilidade

Uma fraqueza em um sistema, código, configuração ou processo que pode ser
explorada para violar a segurança. Exemplos: consulta SQL montada com texto
digitado pelo usuário, senha fraca ou padrão, serviço exposto sem necessidade,
software desatualizado com falha conhecida.

Uma vulnerabilidade, sozinha, não causa dano. Ela é a porta destrancada.

### Ameaça

Tudo que pode explorar uma vulnerabilidade para causar dano: um atacante, um
malware, um erro humano, uma falha de hardware, um desastre natural. Ameaça
é quem ou o que pode entrar pela porta destrancada.

### Risco

A combinação da probabilidade de uma ameaça explorar uma vulnerabilidade com
o impacto que isso causaria. Risco não é só a falha existir: é a chance real
de ela ser explorada naquele contexto e o tamanho do estrago.

Por isso a mesma vulnerabilidade tem riscos diferentes em contextos
diferentes. Um login vulnerável num laboratório isolado é estudo. O mesmo
login exposto na internet, protegendo dados reais, é risco alto.

### Ativo

Tudo que tem valor e precisa ser protegido: dados, sistemas, credenciais,
reputação, disponibilidade do serviço. Antes de avaliar uma falha, pergunte:
qual ativo ela expõe?

## A tríade CID

Toda análise de impacto passa por três perguntas:

### Confidencialidade

Só quem tem autorização acessa a informação. É quebrada quando dados vazam:
banco de dados exposto, senha capturada, arquivo acessível sem login.
Controles típicos: criptografia, controle de acesso, privilégio mínimo.

### Integridade

A informação não é alterada sem autorização e continua confiável. É quebrada
quando alguém modifica dados, código ou configurações indevidamente.
Controles típicos: hashes, assinaturas, controle de versão, logs de auditoria.

### Disponibilidade

O sistema e os dados estão acessíveis quando quem tem autorização precisa.
É quebrada por queda do serviço, ransomware que criptografa arquivos ou
ataque de negação de serviço. Controles típicos: backup testado, redundância,
limites de taxa, monitoramento.

## Como uma falha vira incidente

1. Existe uma **vulnerabilidade** (a fraqueza).
2. Uma **ameaça** encontra e explora essa fraqueza.
3. O **impacto** aparece em confidencialidade, integridade ou disponibilidade.
4. O **risco** era a combinação de probabilidade e impacto antes de acontecer.

Defesa é atuar em cada etapa: corrigir a vulnerabilidade, reduzir a exposição
à ameaça, limitar o impacto com controles e backup.

## Classes comuns de vulnerabilidade

- **Injeção (SQL, comando):** entrada do usuário vira parte de um comando.
  Defesa: consultas parametrizadas, nunca montar comando juntando texto.
- **XSS:** entrada do usuário é exibida como código no navegador de outra
  pessoa. Defesa: escape de saída e validação.
- **Controle de acesso quebrado:** usuário acessa o que não deveria, trocando
  um identificador ou chamando a função direto. Defesa: verificar permissão
  no servidor, em toda requisição.
- **Configuração insegura:** serviço exposto, senha padrão, permissão aberta
  demais. Defesa: privilégio mínimo e revisar o que está exposto.
- **Segredo exposto:** senha ou chave dentro do código ou do repositório.
  Defesa: variáveis de ambiente e cofre de segredos; segredo vazado deve ser
  trocado, não só apagado.
- **Dependência vulnerável:** biblioteca antiga com falha conhecida. Defesa:
  atualizar e acompanhar avisos de segurança.
- **Autenticação fraca:** senha fraca, sem limite de tentativas, sem MFA.
  Defesa: senhas fortes, limite de tentativas e segundo fator.

## Boas práticas

- **Privilégio mínimo:** cada usuário, processo e serviço só com o acesso
  estritamente necessário.
- **Defesa em profundidade:** várias camadas; se uma falhar, outra segura.
- **Nunca confiar na entrada:** tudo que vem do usuário é dado, não comando.
- **Atualizar:** sistema, linguagem, bibliotecas e firmware.
- **Backup testado:** backup que nunca foi restaurado é só uma esperança.
- **MFA:** segundo fator reduz o impacto de senha vazada ou capturada.
- **Logs e monitoramento:** sem registro, não há como saber o que aconteceu.
- **Segredos fora do código:** senha e chave não vão para o repositório.
- **Superfície mínima:** desligue e feche o que não precisa estar exposto.
- **Validar a correção:** corrigir e testar de novo; mitigação sem evidência
  é só intenção.

## Referências para aprofundar

- OWASP Top 10 — classes de vulnerabilidade mais comuns em aplicações web.
- MITRE ATT&CK — táticas e técnicas observadas em ataques reais.
- Documentação oficial da linguagem e do framework usados.
- Guias de hardening do sistema operacional (por exemplo, Ubuntu Server).
