# Phase II Execution Plan: Full-Stack Todo Web App

## Overview

This plan outlines the transformation of the Phase I in-memory console application into a multi-user full-stack web application with persistent storage, authentication, and a beautiful UI. The plan leverages existing JWT middleware and reusable auth skills to deliver a production-ready todo application with modern design aesthetics.

## Current Status

- Phase I: Console application with basic todo functionality completed
- JWT authentication middleware: Already implemented using jwt-verify-skill
- Reusable auth intelligence: AuthSubagent and jwt-verify-skill available
- Architecture foundation: Ready for full-stack implementation

## Milestones & Timeline (Jan 10-17, 2026)

| Day | Goal | Deliverables |
|-----|------|-------------|
| Day 1 (Jan 10) | Database schema & API foundation | SQLModel entities, basic FastAPI endpoints |
| Day 2 (Jan 11) | Authentication integration | Better Auth setup, JWT validation, user isolation |
| Day 3 (Jan 12) | Core API completion | Full CRUD endpoints with auth protection |
| Day 4 (Jan 13) | Frontend UI design | Beautiful Next.js interface with Tailwind |
| Day 5 (Jan 14) | Frontend-backend integration | API calls, JWT handling, responsive design |
| Day 6 (Jan 15) | Testing & refinement | Error handling, edge cases, UI polish |
| Day 7 (Jan 16) | Deployment & documentation | Vercel deployment, README updates, demo video |

## Detailed Task Breakdown

### 1. Database Schema & Models (SQLModel) - Effort: High
- Define SQLModel entities for User and Todo
- Set up Neon PostgreSQL connection using DATABASE_URL
- Implement relationships between users and their todos
- Add indexes for efficient querying by user_id
- Configure Alembic for database migrations

```python
# Example model structure
class Todo(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    description: Optional[str] = None
    status: str = "active"  # active, completed
    due_date: Optional[datetime] = None
    user_id: int = Field(foreign_key="user.id")
    created_at: datetime = Field(default_factory=datetime.now)
```

### 2. Full REST API Implementation - Effort: High
- Create `/api/v1/users/{user_id}/todos` endpoints
- Implement GET, POST, PUT, DELETE operations
- Add PATCH endpoints for status updates (complete/activate)
- Integrate JWT middleware for authentication
- Enforce user_id isolation in all operations
- Implement proper error handling and validation

```python
# Example endpoint structure
@app.get("/api/v1/users/{user_id}/todos")
async def get_user_todos(
    user_id: int,
    current_user: dict = Depends(jwt_verify_skill),
    db: Session = Depends(get_db)
):
    # Verify user_id matches authenticated user
    if current_user["user_id"] != user_id:
        raise HTTPException(status_code=401, detail="Unauthorized")
    # Return user's todos
```

### 3. Better Auth Setup - Effort: Medium-High
- Configure Better Auth for Next.js App Router
- Set up JWT token issuance and validation
- Integrate with existing jwt-verify-skill
- Handle frontend session management
- Implement secure token storage and retrieval

### 4. Frontend UI Design & Components - Effort: High
- Create beautiful, modern UI with soft pastel color palette
- Implement glassmorphism/neumorphism button styles
- Design responsive layouts for all screen sizes
- Create elegant form components with floating labels
- Implement card-based task display with icons and status indicators

```jsx
// Example component structure with Tailwind
const TodoCard = ({ todo }) => (
  <div className="bg-white rounded-xl p-6 shadow-sm border border-gray-100
                  hover:shadow-md transition-all duration-300 transform hover:-translate-y-0.5">
    <div className="flex items-center justify-between">
      <h3 className={`font-medium ${todo.status === 'completed' ? 'line-through text-gray-400' : 'text-gray-800'}`}>
        {todo.title}
      </h3>
      <span className={`px-3 py-1 rounded-full text-xs font-medium ${
        todo.status === 'completed'
          ? 'bg-green-100 text-green-800'
          : 'bg-blue-100 text-blue-800'
      }`}>
        {todo.status}
      </span>
    </div>
  </div>
);
```

### 5. Integration (Frontend ↔ Backend) - Effort: Medium-High
- Implement API calls with JWT token attachment
- Create custom hooks for data fetching
- Handle loading states and error scenarios
- Implement optimistic updates for better UX
- Add toast notifications for user feedback

### 6. Testing, Error Handling, Responsiveness - Effort: Medium
- Add comprehensive error boundaries
- Implement responsive design for mobile/tablet
- Add form validation and error messages
- Test user isolation functionality
- Optimize performance and accessibility

### 7. Deployment - Effort: Low-Medium
- Deploy frontend to Vercel with environment variables
- Prepare backend for local testing
- Configure CORS settings appropriately
- Set up environment for JWT secrets sharing

## UI/UX Design Guidelines

### Color Scheme
- Primary: Soft mint green (#A8E6CF)
- Secondary: Light blue (#B3D9FF)
- Accent: Warm neutral beige (#F5F5DC)
- Success: Pastel green (#B8EAC0)
- Warning: Soft orange (#FFE0B3)
- Error: Gentle pink (#F8BBD0)
- Background: Off-white (#FAFAFA)

### Typography
- Headings: Inter (modern, clean)
- Body: Inter or system fonts
- Font weights: 400 for body, 600 for headings
- Line heights: 1.5 for readability

### Button Styles
- Light shaded appearance with soft shadows
- Rounded corners (rounded-lg or rounded-xl)
- Subtle hover gradients (bg-gradient-to-r)
- Smooth transitions (transition-all duration-300)
- Focus states for accessibility

```css
/* Example button style */
.beautiful-button {
  background: linear-gradient(135deg, #A8E6CF 0%, #B3D9FF 100%);
  border-radius: 12px;
  padding: 12px 24px;
  border: none;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.05);
  transition: all 0.3s ease;
}

.beautiful-button:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 12px rgba(0, 0, 0, 0.1);
  background: linear-gradient(135deg, #96D4B6 0%, #9EC6E7 100%);
}
```

### Component Examples

#### Task Card Component
- Card-based layout with soft shadows
- Status indicators (green check for complete, circle for active)
- Hover effects with subtle elevation
- Clean typography hierarchy

#### Add Form Component
- Floating label inputs with Tailwind
- Elegant focus states with border gradients
- Success/error toasts with animations
- Smooth transitions between states

#### Login Page
- Minimalist design with brand colors
- Social login options if applicable
- Password strength indicators
- Remember me functionality

### Accessibility & Mobile Responsiveness
- Semantic HTML structure
- Proper ARIA attributes
- Keyboard navigation support
- Touch-friendly controls for mobile
- Responsive grid layouts
- Accessible color contrast ratios

## Bonus Integration: Reusable Intelligence Highlight

To earn the +200 bonus points for highlighting reusable intelligence:

1. **AuthSubagent Integration**: Emphasize how the authentication subagent handles complex JWT validation logic, reducing code duplication and improving security.

2. **jwt-verify-skill Usage**: Document how the reusable skill provides consistent authentication across all endpoints, demonstrating the power of modular, reusable components.

3. **Showcase in Demo**: During the demo video, explicitly mention how these reusable components accelerated development and improved code quality.

## Deliverables Checklist

### Required Components
- [ ] Updated README with detailed run/deploy instructions
- [ ] <90s demo video showing login, add/view/edit tasks, beautiful UI
- [ ] Working frontend deployed to Vercel
- [ ] Backend API with full CRUD operations
- [ ] Database integration with Neon PostgreSQL
- [ ] Authentication with Better Auth and JWT
- [ ] User isolation enforcement
- [ ] Responsive, beautiful UI with soft pastel design

### Submission Preparation
- [ ] GitHub repo link ready
- [ ] Vercel frontend deployment link
- [ ] Demo video uploaded
- [ ] WhatsApp submission form completed
- [ ] All Phase II requirements verified

## References

- @specs/constitution.md
- @specs/phase-ii-specify.md
- @specs/features/authentication.md
- @specs/api/rest-endpoints.md

## Risks & Tips

### Common Pitfalls
- **JWT Secret Mismatch**: Ensure BETTER_AUTH_SECRET is identical between frontend and backend environments
- **CORS Issues**: Configure proper CORS settings to allow frontend-backend communication
- **User Isolation Failures**: Double-check that all endpoints validate user_id against authenticated user
- **Database Connection**: Verify Neon PostgreSQL connection strings and SSL settings

### Best Practices
- Test authentication flow thoroughly before moving to UI
- Implement error handling early in development
- Use environment variables for sensitive configuration
- Validate all user inputs on both frontend and backend
- Implement proper loading states for better UX
- Test mobile responsiveness early and often