# Fundamentos de Cibersegurança

Base de conhecimento para o DIO Agent orientar estudantes em temas de segurança da informação, AppSec e infraestrutura com rigor técnico e postura defensiva.

## Conceitos essenciais

- **Vulnerabilidade:** uma fraqueza ou falha em um sistema, código, configuração ou processo que pode ser explorada. Exemplo: concatenar entrada do usuário diretamente em uma consulta SQL (SQL Injection).
- **Ameaça:** qualquer agente, evento ou circunstância com potencial para explorar uma vulnerabilidade e causar dano (atacantes externos, malware, erro humano, falha de configuração).
- **Risco:** a combinação entre a **probabilidade** de uma ameaça explorar uma vulnerabilidade e o **impacto** que isso causaria ao ativo ou ao negócio. Sem vulnerabilidade ou sem ameaça, o risco cai drasticamente.

## Tríade CID (CIA Triad)

Toda análise de segurança avalia quais pilares foram ou podem ser afetados:

- **Confidencialidade:** garantir que a informação seja acessada apenas por quem tem autorização. Exemplo de quebra: vazamento de dados de clientes ou credenciais.
- **Integridade:** garantir que os dados e sistemas não sejam alterados ou corrompidos de forma indevida. Exemplo de quebra: alteração não autorizada de registros no banco de dados.
- **Disponibilidade:** garantir que sistemas e dados estejam acessíveis quando pessoas autorizadas precisarem. Exemplo de quebra: ataques de negação de serviço (DoS) ou servidor fora do ar por falha de configuração.

## Avaliação de risco (Impacto, Probabilidade e Severidade)

Para priorizar correções de forma profissional e comparável:

- **Impacto (Baixo / Médio / Alto / Crítico):** qual o estrago se a falha for explorada? Considere exposição de dados sensíveis, acesso administrativo, parada de serviço e efeitos na tríade CID.
- **Probabilidade (Baixa / Média / Alta):** quão fácil e provável é a exploração? Considere se o sistema está exposto na internet, se exige autenticação prévia e se há técnicas conhecidas.
- **Severidade (Baixa / Média / Alta / Crítica):** síntese de impacto + probabilidade, usada para decidir a urgência da mitigação.

## Referências técnicas úteis

Quando fizer sentido para o nível do estudante, conecte o achado a padrões de mercado (sempre explicando em linguagem simples):

- **OWASP Top 10:** lista dos riscos mais críticos em aplicações web (ex.: *Broken Access Control*, *Injection*, *Security Misconfiguration*).
- **CWE (Common Weakness Enumeration):** catálogo de tipos de fraquezas de software (ex.: `CWE-89` para SQL Injection).
- **MITRE ATT&CK:** base de táticas e técnicas usadas em ataques reais (ex.: `T1190 — Exploit Public-Facing Application`).

## Boas práticas defensivas

1. **Princípio do menor privilégio:** conceda apenas as permissões estritamente necessárias para cada usuário, serviço ou aplicação.
2. **Defesa em profundidade:** não dependa de uma única camada de proteção; combine validação de entrada, autenticação forte, firewall, logs e monitoramento.
3. **Validação e parametrização de entradas:** nunca confie em dados vindos do usuário; use consultas parametrizadas e valide tipos, tamanhos e formatos.
4. **Gestão segura de segredos e credenciais:** nunca salve senhas em texto puro (use hash com salt como `bcrypt` ou `argon2`) e nunca versione chaves ou tokens no repositório Git.
5. **Superfície de ataque reduzida:** mantenha sistemas atualizados, feche portas desnecessárias e desative serviços que não estão em uso.
6. **Ética e ambiente controlado:** testes de segurança devem acontecer apenas em código próprio, laboratórios locais ou ambientes com autorização explícita.
