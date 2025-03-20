# AzureSearchHub

## Descrição

O **AzureSearchHub** é uma classe Python que facilita a interação com o serviço Azure Cognitive Search. Suas principais funcionalidades incluem:

- **Recuperação de Esquema de Índice**: Obtém a definição completa de um índice existente no serviço.
- **Duplicação de Índice**: Cria uma cópia de um índice existente com um novo nome.
- **Recuperação de Documentos Vetoriais**: Busca todos os documentos presentes em um índice específico.
- **Transferência de Documentos**: Carrega documentos de um índice existente para um novo índice.

## Configuração

Antes de utilizar a classe, configure as seguintes variáveis de ambiente no arquivo `.env`:

```env
NAME_SEARCH_SERVICES=<Nome do Serviço de Pesquisa>
ADMIN_KEY=<Chave de Administrador>
INDEX_NAME=<Nome do Índice Existente>
NEW_NAME_INDEX=<Nome do Novo Índice>
