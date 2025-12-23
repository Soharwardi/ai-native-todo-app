# UI Components Specification - Phase II

## Purpose
Define the UI components for the Next.js frontend application with App Router. This specification ensures a consistent, responsive, and accessible user interface that connects to the backend API endpoints.

## Technology Stack
- **Framework**: Next.js 14+ with App Router
- **Styling**: Tailwind CSS or equivalent utility-first CSS framework
- **State Management**: React state hooks and server actions where appropriate
- **API Integration**: Fetch API with proper error handling
- **Authentication**: Integration with Better Auth

## Component Structure
All components follow the Next.js App Router structure with server and client components appropriately separated.

## Core UI Components

### 1. Layout Components

#### RootLayout
- **Location**: `app/layout.tsx`
- **Purpose**: Global application layout with metadata
- **Props**: children (ReactNode)
- **Features**: 
  - Global styles and fonts
  - Metadata configuration
  - Global context providers

#### MainLayout
- **Location**: `components/layout/MainLayout.tsx`
- **Purpose**: Main application layout with header, navigation, and content area
- **Props**: children (ReactNode), title (string, optional)
- **Features**:
  - Responsive navigation header
  - User profile dropdown
  - Mobile menu toggle
  - Main content area with consistent padding
  - Footer with application information

#### AuthLayout
- **Location**: `components/layout/AuthLayout.tsx`
- **Purpose**: Layout for authentication pages
- **Props**: children (ReactNode)
- **Features**:
  - Centered auth form container
  - Branding and logo
  - Background styling
  - Link to other auth options

### 2. Navigation Components

#### NavigationBar
- **Location**: `components/navigation/NavigationBar.tsx`
- **Purpose**: Top navigation bar with user authentication status
- **Props**: None
- **Features**:
  - Logo/home link
  - Navigation links (Dashboard, Profile)
  - User profile dropdown with logout
  - Mobile hamburger menu
  - Responsive design

#### MobileMenu
- **Location**: `components/navigation/MobileMenu.tsx`
- **Purpose**: Mobile-friendly navigation menu
- **Props**: isOpen (boolean), onClose (function)
- **Features**:
  - Slide-in overlay
  - Navigation links
  - User profile section
  - Close button

### 3. Authentication Components

#### LoginForm
- **Location**: `components/auth/LoginForm.tsx`
- **Purpose**: User login form with validation
- **Props**: onSuccess (callback function)
- **Features**:
  - Email input with validation
  - Password input with show/hide toggle
  - Submit button with loading state
  - Form validation and error handling
  - "Forgot password" link
  - Link to registration

#### RegisterForm
- **Location**: `components/auth/RegisterForm.tsx`
- **Purpose**: User registration form with validation
- **Props**: onSuccess (callback function)
- **Features**:
  - Name input with validation
  - Email input with validation
  - Password input with strength indicator
  - Confirm password with match validation
  - Submit button with loading state
  - Form validation and error handling
  - Link to login

#### ProfileDropdown
- **Location**: `components/auth/ProfileDropdown.tsx`
- **Purpose**: User profile menu in navigation
- **Props**: user (user object)
- **Features**:
  - User avatar/name display
  - Dropdown menu with options
  - Logout functionality
  - Profile settings link

### 4. Task Management Components

#### TaskForm
- **Location**: `components/tasks/TaskForm.tsx`
- **Purpose**: Form for creating and updating tasks
- **Props**: task (optional task object for editing), onSuccess (callback)
- **Features**:
  - Text area for task description
  - Completed status toggle
  - Submit button with loading state
  - Form validation
  - Cancel button

#### TaskItem
- **Location**: `components/tasks/TaskItem.tsx`
- **Purpose**: Display individual task with action controls
- **Props**: task (task object), onEdit (function), onDelete (function), onCompleteToggle (function)
- **Features**:
  - Task description display
  - Completion status indicator
  - Edit button
  - Delete button
  - Checkbox for completion status
  - Hover effects
  - Responsive design

#### TaskList
- **Location**: `components/tasks/TaskList.tsx`
- **Purpose**: Display list of tasks with filtering options
- **Props**: tasks (array of task objects), onEdit, onDelete, onCompleteToggle (functions)
- **Features**:
  - Filter controls (all, completed, incomplete)
  - Sort options (newest first, oldest first)
  - Empty state handling
  - Loading state
  - Error handling
  - Responsive grid/list view

#### TaskStats
- **Location**: `components/tasks/TaskStats.tsx`
- **Purpose**: Display task statistics and summary
- **Props**: stats (stats object with counts)
- **Features**:
  - Total tasks count
  - Completed tasks count
  - Incomplete tasks count
  - Progress percentage
  - Visual indicators

### 5. Data Display Components

#### LoadingSpinner
- **Location**: `components/ui/LoadingSpinner.tsx`
- **Purpose**: Display loading state during API calls
- **Props**: size (string), className (string, optional)
- **Features**:
  - Animated spinner
  - Configurable size
  - Accessible loading indicator

#### ErrorMessage
- **Location**: `components/ui/ErrorMessage.tsx`
- **Purpose**: Display error messages to users
- **Props**: message (string), onDismiss (optional function)
- **Features**:
  - Error icon
  - Clear error message
  - Dismiss option
  - Styling for error state

#### SuccessMessage
- **Location**: `components/ui/SuccessMessage.tsx`
- **Purpose**: Display success messages to users
- **Props**: message (string), onDismiss (optional function)
- **Features**:
  - Success icon
  - Clear success message
  - Auto-dismiss option
  - Styling for success state

### 6. Page Components

#### DashboardPage
- **Location**: `app/dashboard/page.tsx`
- **Purpose**: Main dashboard showing user tasks
- **Features**:
  - Task creation form
  - Task list with filtering
  - Task statistics
  - Welcome message for user

#### AuthPage
- **Location**: `app/auth/page.tsx`
- **Purpose**: Combined login and registration page
- **Features**:
  - Tabbed interface for login/register
  - Form switching
  - Social login options (if applicable)

#### ProfilePage
- **Location**: `app/profile/page.tsx`
- **Purpose**: User profile management page
- **Features**:
  - User information display
  - Profile editing form
  - Account settings
  - Security options

## API Integration Components

### 1. API Service Hooks
- **Location**: `hooks/useApi.ts`
- **Purpose**: Custom hooks for API interactions
- **Features**:
  - Authentication token management
  - Error handling
  - Loading states
  - Retry logic
  - Type-safe API calls

### 2. Server Actions Components
- **Location**: `lib/actions/`
- **Purpose**: Server-side API interactions
- **Features**:
  - Task CRUD operations
  - Authentication operations
  - Form submission handlers
  - Type-safe server functions

## Responsive Design Requirements
- Mobile-first design approach
- Responsive breakpoints: 
  - Mobile: 320px - 767px
  - Tablet: 768px - 1023px
  - Desktop: 1024px+
- Touch-friendly interface elements
- Accessible color contrast ratios
- Keyboard navigation support
- Screen reader compatibility

## Accessibility Requirements
- Semantic HTML structure
- Proper ARIA attributes
- Keyboard navigation support
- Focus management
- Screen reader compatibility
- Color-blind friendly color schemes
- Alt text for images
- Proper heading hierarchy

## Styling Guidelines
- Use Tailwind CSS utility classes
- Consistent color palette:
  - Primary: Blue-600 (for actions and links)
  - Secondary: Gray-200 (for backgrounds)
  - Success: Green-500 (for success states)
  - Error: Red-500 (for errors)
  - Warning: Yellow-500 (for warnings)
- Consistent spacing using Tailwind spacing scale
- Typography hierarchy with proper font weights
- Consistent component sizing and padding

## State Management
- Use React hooks (useState, useEffect, useContext) for local state
- Use Next.js App Router for server state
- Implement proper error boundaries
- Handle loading states appropriately
- Implement optimistic updates where appropriate

## Performance Considerations
- Code splitting and lazy loading for components
- Image optimization using Next.js Image component
- Proper caching strategies
- Minimize bundle size
- Implement virtual scrolling for large lists if needed

## Implementation Requirements
- Use TypeScript for type safety
- Implement proper error boundaries
- Include comprehensive loading states
- Ensure all components are properly typed
- Follow Next.js best practices for App Router
- Implement proper SEO metadata
- Include proper testing setup (Jest/React Testing Library)