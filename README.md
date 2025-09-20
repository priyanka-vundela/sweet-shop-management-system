# Sweet Shop Management System

A full-stack web application for managing a sweet shop's inventory, built with FastAPI (backend) and React (frontend), following Test-Driven Development (TDD) principles.

## Features

### Backend API
- **User Authentication**: JWT-based authentication with user registration and login
- **Sweet Management**: CRUD operations for managing sweets inventory
- **Inventory Management**: Purchase and restock functionality
- **Search & Filter**: Search sweets by name, category, or price range
- **Role-based Access**: Admin and regular user roles

### Frontend Application
- **Modern React SPA**: Built with React and modern UI components
- **User Authentication**: Login and registration forms
- **Sweet Dashboard**: Display all available sweets with search and filter
- **Purchase Interface**: Buy sweets with real-time inventory updates
- **Admin Panel**: Manage sweets inventory (add, edit, delete, restock)

## Technology Stack

### Backend
- **Framework**: FastAPI
- **Database**: MongoDB
- **Authentication**: JWT (JSON Web Tokens)
- **Testing**: pytest
- **Documentation**: FastAPI auto-generated docs

### Frontend
- **Framework**: React
- **UI Library**: Material-UI (MUI)
- **State Management**: React Context API
- **HTTP Client**: Axios
- **Testing**: Jest and React Testing Library

## Project Structure

```
sweet-shop-management/
├── backend/                 # FastAPI backend
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py         # FastAPI application entry point
│   │   ├── models/         # Database models
│   │   ├── schemas/        # Pydantic schemas
│   │   ├── api/            # API routes
│   │   ├── core/           # Core configuration
│   │   └── services/       # Business logic
│   ├── tests/              # Backend tests
│   ├── requirements.txt    # Python dependencies
│   └── Dockerfile
├── frontend/               # React frontend
│   ├── src/
│   │   ├── components/     # React components
│   │   ├── pages/          # Page components
│   │   ├── services/       # API services
│   │   ├── context/        # React context
│   │   └── utils/          # Utility functions
│   ├── public/
│   ├── package.json
│   └── Dockerfile
├── docs/                   # Documentation
└── README.md
```

## Setup Instructions

### Prerequisites
- Python 3.8+
- Node.js 16+
- MongoDB
- Git

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your MongoDB connection string and JWT secret
```

5. Run the application:
```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`
API documentation at `http://localhost:8000/docs`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm start
```

The application will be available at `http://localhost:3000`

### Database Setup

1. Install and start MongoDB
2. Create a database named `sweet_shop`
3. Update the connection string in your `.env` file

## Testing

### Backend Tests
```bash
cd backend
pytest
```

### Frontend Tests
```bash
cd frontend
npm test
```

## API Endpoints

### Authentication
- `POST /api/auth/register` - User registration
- `POST /api/auth/login` - User login

### Sweets Management (Protected)
- `GET /api/sweets` - Get all sweets
- `POST /api/sweets` - Add new sweet (Admin)
- `GET /api/sweets/search` - Search sweets
- `PUT /api/sweets/{id}` - Update sweet (Admin)
- `DELETE /api/sweets/{id}` - Delete sweet (Admin)

### Inventory Management (Protected)
- `POST /api/sweets/{id}/purchase` - Purchase sweet
- `POST /api/sweets/{id}/restock` - Restock sweet (Admin)

## My AI Usage

### AI Tools Used
- **Claude (Anthropic)**: Primary AI assistant for code generation, debugging, and architectural decisions
- **GitHub Copilot**: Code completion and boilerplate generation

### How AI Was Used

1. **Project Architecture**: Used Claude to design the overall system architecture, including database schema design, API endpoint structure, and frontend component hierarchy.

2. **Code Generation**: Leveraged Claude to generate initial boilerplate code for:
   - FastAPI application structure
   - Pydantic models and schemas
   - React component templates
   - Database connection and configuration

3. **Test Development**: Used Claude to generate comprehensive test cases following TDD principles, including:
   - Unit tests for business logic
   - Integration tests for API endpoints
   - Frontend component tests

4. **Debugging and Optimization**: AI assistance in:
   - Identifying and fixing authentication issues
   - Optimizing database queries
   - Resolving React state management problems

5. **Documentation**: AI helped generate comprehensive documentation, including:
   - API documentation
   - Setup instructions
   - Code comments and docstrings

### Reflection on AI Impact

The AI tools significantly accelerated the development process while maintaining code quality. Claude's ability to understand context and generate coherent, well-structured code was particularly valuable. The AI helped maintain consistency across the codebase and suggested best practices that I might not have considered initially.

However, I found that AI-generated code often required careful review and modification to fit the specific requirements. The most effective approach was using AI for initial scaffolding and then manually refining the code to ensure it met the exact specifications and followed our coding standards.

The combination of AI assistance with traditional development practices resulted in a more robust and maintainable codebase than I could have produced in the same timeframe working alone.

## Screenshots

*Screenshots will be added after frontend implementation*

## License

This project is part of a technical assessment and is not intended for commercial use.

## Contributing

This is a personal project for technical assessment purposes.
