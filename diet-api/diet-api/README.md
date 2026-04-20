# 🥗 Daily Diet API

API RESTful para controle de dieta diária, desenvolvida com Flask e SQLAlchemy.

## 🚀 Instalação

```bash
pip install -r requirements.txt
python run.py
```

A API estará disponível em `http://localhost:5000`.

---

## 📋 Estrutura do Projeto

```
diet-api/
├── app/
│   ├── __init__.py     # Factory da aplicação Flask
│   ├── database.py     # Configuração do SQLAlchemy
│   ├── models.py       # Modelo Meal
│   └── routes.py       # Blueprint com todas as rotas
├── run.py              # Entrypoint
└── requirements.txt
```

---

## 🗄️ Modelo: Meal (Refeição)

| Campo           | Tipo     | Descrição                                 |
|-----------------|----------|-------------------------------------------|
| `id`            | Integer  | Identificador único (auto)                |
| `name`          | String   | Nome da refeição (obrigatório)            |
| `description`   | Text     | Descrição detalhada (opcional)            |
| `meal_datetime` | DateTime | Data e hora da refeição                   |
| `on_diet`       | Boolean  | Se está dentro da dieta (obrigatório)     |
| `created_at`    | DateTime | Data de criação (auto)                    |
| `updated_at`    | DateTime | Data da última atualização (auto)         |

---

## 📡 Endpoints

### `POST /meals` — Criar refeição

**Body JSON:**
```json
{
  "name": "Almoço",
  "description": "Frango grelhado com salada",
  "meal_datetime": "2024-04-20T12:30:00",
  "on_diet": true
}
```

**Resposta 201:**
```json
{
  "message": "Meal created successfully",
  "meal": { ... }
}
```

---

### `GET /meals` — Listar todas as refeições

**Resposta 200:**
```json
{
  "meals": [ { ... }, { ... } ],
  "total": 2
}
```

---

### `GET /meals/<id>` — Buscar refeição por ID

**Resposta 200:**
```json
{
  "meal": {
    "id": 1,
    "name": "Almoço",
    "description": "Frango grelhado com salada",
    "meal_datetime": "2024-04-20T12:30:00",
    "on_diet": true,
    "created_at": "...",
    "updated_at": "..."
  }
}
```

**Resposta 404:**
```json
{ "error": "Meal not found" }
```

---

### `PUT /meals/<id>` — Atualizar refeição

Aceita qualquer subconjunto dos campos (atualização parcial).

**Body JSON:**
```json
{
  "name": "Almoço fit",
  "on_diet": true
}
```

**Resposta 200:**
```json
{
  "message": "Meal updated successfully",
  "meal": { ... }
}
```

---

### `DELETE /meals/<id>` — Deletar refeição

**Resposta 200:**
```json
{ "message": "Meal deleted successfully" }
```

---

### `GET /meals/metrics` — Métricas da dieta

**Resposta 200:**
```json
{
  "total_meals": 10,
  "on_diet": 7,
  "off_diet": 3,
  "diet_percentage": 70.0,
  "best_on_diet_streak": 5
}
```

| Campo                 | Descrição                                         |
|-----------------------|---------------------------------------------------|
| `total_meals`         | Total de refeições registradas                    |
| `on_diet`             | Refeições dentro da dieta                         |
| `off_diet`            | Refeições fora da dieta                           |
| `diet_percentage`     | Percentual de refeições dentro da dieta           |
| `best_on_diet_streak` | Maior sequência consecutiva dentro da dieta       |

---

## 🧪 Exemplos com curl

```bash
# Criar
curl -X POST http://localhost:5000/meals \
  -H "Content-Type: application/json" \
  -d '{"name":"Café da manhã","on_diet":true}'

# Listar
curl http://localhost:5000/meals

# Detalhes
curl http://localhost:5000/meals/1

# Atualizar
curl -X PUT http://localhost:5000/meals/1 \
  -H "Content-Type: application/json" \
  -d '{"on_diet":false}'

# Deletar
curl -X DELETE http://localhost:5000/meals/1

# Métricas
curl http://localhost:5000/meals/metrics
```
