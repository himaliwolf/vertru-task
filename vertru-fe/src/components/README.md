# Vertru Frontend Components

This directory contains the React components for the Vertru frontend application.

## Components

- **FileUpload**: A component for handling file uploads with support for various file types
- **TaskList**: A component for displaying and managing task lists

## Running the Project Locally

### Prerequisites

Make sure you have the following installed on your machine:

- **Node.js** (version 16 or higher)
- **npm** or **yarn** package manager

### Installation

1. **Clone the repository** (if you haven't already):

   ```bash
   git clone <repository-url>
   cd vertru-fe
   ```

2. **Install dependencies**:
   ```bash
   npm install
   ```

### Development Server

To start the development server:

```bash
npm run dev
```

This will start the Vite development server, typically on `http://localhost:5173`. The server will automatically reload when you make changes to the code.

### Available Scripts

- **`npm run dev`** - Starts the development server
- **`npm run build`** - Builds the app for production

### Project Structure

```
src/
├── components/          # Reusable React components
│   ├── FileUpload.tsx   # File upload component
│   ├── FileUpload.css   # Styles for FileUpload
│   ├── TaskList.tsx     # Task list component
│   └── TaskList.css     # Styles for TaskList
├── assets/              # Static assets
├── App.tsx              # Main App component
├── main.tsx             # Application entry point
└── index.css            # Global styles
```

### Technology Stack

- **React 19** - UI library
- **TypeScript** - Type-safe JavaScript
- **Vite** - Build tool and dev server

### Troubleshooting

- **Port already in use**: If port 5173 is already in use, Vite will automatically try the next available port.
- **Dependencies issues**: Delete `node_modules` folder and `package-lock.json`, then run `npm install` again.
- **TypeScript errors**: Make sure all dependencies are properly installed and check the TypeScript configuration files.

For more information about the project configuration, see the main README.md in the project root.
