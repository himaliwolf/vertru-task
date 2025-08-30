# Vertru Frontend

A React TypeScript application built with Vite for the Vertru task management system.

## Prerequisites

Before running this application locally, make sure you have the following installed:

- **Node.js** (version 18 or higher)
- **npm** or **yarn** package manager

You can check if you have Node.js installed by running:

```bash
node --version
npm --version
```

## Getting Started

### 1. Clone the Repository

If you haven't already, clone the repository:

```bash
git clone <repository-url>
cd vertru-task/vertru-fe
```

### 2. Install Dependencies

Install the required dependencies using npm:

```bash
npm install
```

Or if you prefer yarn:

```bash
yarn install
```

### 3. Run the Development Server

Start the development server:

```bash
npm run dev
```

The application will start and be available at:

```
http://localhost:5173
```

The development server includes:

- Hot Module Replacement (HMR) for instant updates
- TypeScript compilation
- ESLint integration

## Project Structure

```
vertru-fe/
├── public/          # Static assets
├── src/
│   ├── components/  # React components
│   ├── assets/      # Images, icons, etc.
│   ├── App.tsx      # Main App component
│   ├── main.tsx     # Application entry point
│   └── ...
├── index.html       # HTML template
├── package.json     # Dependencies and scripts
├── vite.config.ts   # Vite configuration
└── tsconfig.json    # TypeScript configuration
```

## Technologies Used

- **React 19** - Frontend framework
- **TypeScript** - Type-safe JavaScript
- **Vite** - Build tool and development server

## Troubleshooting

### Port Already in Use

If port 5173 is already in use, Vite will automatically try the next available port. You can also specify a custom port:

```bash
npm run dev -- --port 3000
```

### Clear Cache

If you encounter issues, try clearing the node modules and reinstalling:

```bash
rm -rf node_modules package-lock.json
npm install
```

### TypeScript Errors

Make sure all dependencies are installed and TypeScript is properly configured. Run:

```bash
npm run build
```

This will show any TypeScript compilation errors.
