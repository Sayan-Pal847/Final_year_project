# CareerCraft Backend

FastAPI-based backend service for the CareerCraft platform, providing AI-powered career development features.

## Features

- **User Authentication**: JWT-based authentication with secure password hashing
- **Resume Processing**: Parse and analyze PDF/DOCX resumes using AI
- **Job Matching**: Intelligent job recommendations based on skills and preferences
- **Interview Preparation**: Generate mock interview questions and provide feedback
- **Skill Gap Analysis**: Identify missing skills for target job roles
- **Cover Letter Generation**: AI-assisted cover letter creation
- **Study Materials**: Curated learning resources and study plans

## Tech Stack

- **Framework**: FastAPI 0.111.0
- **Database**: MongoDB with Motor (async driver)
- **Authentication**: JWT with bcrypt
- **AI/ML**: OpenAI GPT, Sentence Transformers, spaCy
- **File Processing**: PyPDF, python-docx
- **Web Scraping**: DuckDuckGo Search, SerpAPI

## Setup

### Prerequisites

- Python 3.11+
- MongoDB (local or Atlas)
- OpenAI API key

### Installation

1. **Create virtual environment**:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # Windows
   # source .venv/bin/activate  # Linux/Mac
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment**:
   ```bash
   cp env_example.txt .env
   # Edit .env with your configuration
   ```

4. **Set up database**:
   - For local MongoDB: Ensure MongoDB is running on localhost:27017
   - For MongoDB Atlas: Update MONGO_URI in .env

5. **Run the application**:
   ```bash
   uvicorn app.main:app --reload
   ```

The API will be available at `http://localhost:8000`

## API Documentation

Once the server is running, visit:
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `MONGO_URI` | MongoDB connection string | Yes |
| `DATABASE_NAME` | Database name | Yes |
| `SECRET_KEY` | JWT secret key | Yes |
| `OPENAI_API_KEY` | OpenAI API key | Yes |
| `ALGORITHM` | JWT algorithm | No (default: HS256) |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token expiration | No (default: 30) |

## Project Structure

```
app/
├── main.py                 # FastAPI application entry point
├── config.py              # Configuration settings
├── models/                 # Database models
│   ├── user.py
│   ├── job.py
│   └── resume.py
├── routes/                 # API endpoints
│   ├── auth.py
│   ├── job.py
│   ├── resume.py
│   ├── interview.py
│   ├── cover_letter.py
│   ├── gap_analysis.py
│   └── study_materials.py
├── services/               # Business logic
│   ├── resume_parser.py
│   ├── recommender.py
│   ├── interview.py
│   ├── cover_letter.py
│   ├── jd_parser.py
│   └── similarity_model.py
├── utils/                  # Utility functions
│   ├── auth_utils.py
│   └── file_utils.py
└── db/                     # Database configuration
    ├── mongo.py
    └── init_db.py
```

## Development

### Running Tests

```bash
python -m pytest
```

### Code Style

The project follows PEP 8 style guidelines. Use a formatter like `black` for consistent code style.

### Database Migrations

Database schema changes should be handled through the models in the `app/models/` directory.

## API Endpoints

### Authentication
- `POST /api/v1/auth/register` - User registration
- `POST /api/v1/auth/login` - User login
- `POST /api/v1/auth/refresh` - Refresh token

### Resume Management
- `POST /api/v1/resume/upload` - Upload resume
- `GET /api/v1/resume/{resume_id}` - Get resume details
- `PUT /api/v1/resume/{resume_id}` - Update resume
- `DELETE /api/v1/resume/{resume_id}` - Delete resume

### Job Management
- `GET /api/v1/jobs/` - List jobs
- `POST /api/v1/jobs/` - Create job posting
- `GET /api/v1/jobs/{job_id}` - Get job details
- `POST /api/v1/jobs/match` - Get job recommendations

### Interview Preparation
- `POST /api/v1/interview/generate` - Generate interview questions
- `POST /api/v1/interview/feedback` - Get interview feedback

### Cover Letters
- `POST /api/v1/cover-letter/generate` - Generate cover letter

### Skill Gap Analysis
- `POST /api/v1/gap-analysis/analyze` - Analyze skill gaps

### Study Materials
- `GET /api/v1/study-materials/` - Get study materials
- `POST /api/v1/study-materials/search` - Search study materials

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is part of a final year academic project.
