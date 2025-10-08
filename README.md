# 🎯 CareerPath AI - Smart Job Role Predictor with AI-Powered Roadmaps

A comprehensive AI-powered career guidance system that predicts job roles based on your skills and provides personalized career roadmaps with related job suggestions.

## ✨ Features

### 🔮 **Smart Job Prediction**
- Advanced ML model trained on career data
- Analyzes 21+ personal and professional attributes
- Provides accurate job role recommendations
- User authentication and prediction history

### 🤖 **AI-Powered Career Roadmaps**
- **Comprehensive Learning Paths**: Phase-by-phase skill development
- **Project Portfolio Ideas**: Industry-relevant projects for all skill levels
- **3 Related Career Paths**: Explore similar roles with transition guidance
- **Learning Resources**: Curated courses, books, and practice platforms
- **Download Options**: Save all generated content as markdown files

### 🎯 **Key Capabilities**
- **Personalized Guidance**: Tailored to your predicted job role
- **Industry-Current Content**: AI-generated content with latest trends
- **Complete Career Planning**: From learning to portfolio building
- **Actionable Roadmaps**: Step-by-step progression guides

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- OpenAI API key (for AI-powered roadmaps)

### Installation

1. **Clone the repository**
```bash
git clone <repository-url>
cd Running_code
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Configure OpenAI API (Required for AI features)**
- Get your API key from [OpenAI Platform](https://platform.openai.com/api-keys)
- Update `config.py` with your API key:
```python
OPENAI_API_KEY = "your-openai-api-key-here"
```

4. **Run the application**
```bash
streamlit run ui.py
```

5. **Access the app**
- Open your browser to `http://localhost:8501`
- Register an account or use demo mode
- Input your details and get job predictions
- Generate AI-powered roadmaps with one click!

## 🎮 How to Use

### Step 1: Authentication
- **Register**: Create a new account with your details
- **Login**: Access your personalized dashboard
- **Demo Mode**: Try without registration (predictions not saved)

### Step 2: Job Prediction
Fill in your profile:
- **Skills & Experience**: Logic rating, coding skills, hackathons, public speaking
- **Learning & Preferences**: Self-learning, extra courses, teamwork, introversion
- **Interests**: Preferred books, workshops, subjects, career areas
- **Goals**: Company type, management/technical aspirations

### Step 3: Get Your Prediction
- Click "**🔍 Predict My Career Path**"
- View your recommended job role
- See your profile summary and key metrics

### Step 4: Generate AI Roadmap
- Click "**🗺️ Generate AI Career Roadmap & Related Jobs**"
- Explore comprehensive guidance across 3 tabs:
  - **🎯 Career Roadmap**: Complete learning path with phases and milestones
  - **🏗️ Project Ideas**: Portfolio-building projects from beginner to advanced
  - **🔗 Related Careers**: 3 related job paths with transition guidance

### Step 5: Take Action
- **Download** all generated content as markdown files
- **Get Learning Resources** with curated courses and materials
- **View Career Tips** for success strategies
- **Try Another Prediction** to explore different paths

## 🤖 AI Features

### Powered by OpenAI GPT-4
- **Real-time Content Generation**: Current industry insights and trends
- **Personalized Recommendations**: Tailored to your specific job role
- **Comprehensive Coverage**: Technical skills, soft skills, and career strategy
- **Actionable Guidance**: Specific steps, timelines, and resources

### Generated Content Includes:
- **Learning Phases**: Foundation → Intermediate → Advanced → Expert
- **Technical Skills**: Programming languages, frameworks, tools
- **Career Milestones**: Entry-level → Mid-level → Senior-level progression
- **Certifications**: Industry-recognized credentials and their value
- **Project Portfolio**: Beginner to advanced projects with technologies
- **Related Careers**: Similar roles with transition strategies
- **Learning Resources**: Courses, books, practice platforms, communities

## 📊 Supported Job Roles

The system can predict and generate roadmaps for various roles including:
- **Tech Roles**: Software Engineer, Data Scientist, DevOps Engineer, Full Stack Developer
- **AI/ML Roles**: Machine Learning Engineer, AI Engineer, Data Analyst
- **Specialized Roles**: Cybersecurity Specialist, Cloud Architect, Mobile Developer
- **Business Roles**: Product Manager, Business Analyst
- **Design Roles**: UI/UX Designer, Frontend Developer

## 💾 Data & Privacy

- **Local Database**: SQLite database for user data and prediction history
- **Secure Authentication**: Password hashing with SHA-256
- **Privacy**: Your data stays on your system
- **API Usage**: Only job role names sent to OpenAI for roadmap generation

## 🛠️ Technical Architecture

### Machine Learning Model
- **Algorithm**: Trained on career progression data
- **Features**: 21 input parameters covering skills, preferences, and goals
- **Output**: Job role prediction with confidence
- **Format**: Pickle-serialized model for fast inference

### AI Integration
- **OpenAI GPT-4**: For roadmap and content generation
- **Efficient API Usage**: Optimized prompts for comprehensive responses
- **Error Handling**: Graceful fallbacks if AI services are unavailable
- **Caching**: Streamlit caching for improved performance

### Tech Stack
- **Frontend**: Streamlit with custom CSS styling
- **Backend**: Python with scikit-learn, pandas, numpy
- **Database**: SQLite for user management
- **AI**: OpenAI API for content generation
- **Deployment**: Local hosting with easy cloud deployment options

## 🚨 Troubleshooting

### AI Features Not Working?
1. Check your OpenAI API key in `config.py`
2. Ensure you have internet connectivity
3. Verify your OpenAI account has available credits
4. Check console for specific error messages

### Model Loading Issues?
1. Ensure all pickle files are present in the project directory
2. Check that dependencies are properly installed
3. Try reinstalling scikit-learn: `pip install --upgrade scikit-learn`

### Database Issues?
1. Check if `career_predictor.db` file exists
2. Ensure write permissions in the project directory
3. Delete the database file to reset (will lose user data)

## 🔄 Updates & Maintenance

### Regular Updates
- **Model Retraining**: Periodically update with new career data
- **AI Prompts**: Refine prompts for better roadmap quality
- **Job Roles**: Add support for emerging career paths
- **Resources**: Update learning resources and certifications

### Contributing
- Fork the repository
- Create feature branches for new functionality
- Test thoroughly before submitting pull requests
- Update documentation for new features

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **OpenAI**: For providing GPT-4 API for intelligent content generation
- **Streamlit**: For the excellent web app framework
- **Scikit-learn**: For machine learning capabilities
- **Career Data**: Based on comprehensive career progression research

---

## 💡 Pro Tips

1. **Be Honest**: Provide accurate information for better predictions
2. **Try Variations**: Test different input combinations to explore options
3. **Use Downloads**: Save generated roadmaps for offline reference
4. **Follow Phases**: Start with foundation skills before advancing
5. **Build Portfolio**: Use the project ideas to create impressive portfolios
6. **Network**: Use the community resources mentioned in roadmaps
7. **Stay Updated**: Check back for new features and updated content

**Ready to transform your career journey? 🚀** 