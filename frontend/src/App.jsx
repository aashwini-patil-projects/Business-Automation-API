import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom';
import { LayoutDashboard, Upload as UploadIcon } from 'lucide-react';
import UploadPage from './pages/UploadPage';
import JobDetailsPage from './pages/JobDetailsPage';
import DashboardPage from './pages/DashboardPage';
import './index.css';

function App() {
  return (
    <Router>
      <div className="min-h-screen bg-gray-50">
        {/* Navigation */}
        <nav className="bg-white shadow-sm border-b border-gray-200">
          <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div className="flex justify-between h-16">
              <div className="flex items-center">
                <Link to="/" className="flex items-center">
                  <div className="w-10 h-10 bg-gradient-to-br from-blue-600 to-indigo-600 rounded-lg flex items-center justify-center mr-3">
                    <span className="text-white font-bold text-xl">BA</span>
                  </div>
                  <span className="text-xl font-bold text-gray-800">
                    Business Automation
                  </span>
                </Link>
              </div>
              
              <div className="flex items-center space-x-4">
                <Link
                  to="/"
                  className="flex items-center px-4 py-2 text-gray-700 hover:text-blue-600 transition-colors"
                >
                  <UploadIcon className="w-4 h-4 mr-2" />
                  Upload
                </Link>
                <Link
                  to="/dashboard"
                  className="flex items-center px-4 py-2 text-gray-700 hover:text-blue-600 transition-colors"
                >
                  <LayoutDashboard className="w-4 h-4 mr-2" />
                  Dashboard
                </Link>
              </div>
            </div>
          </div>
        </nav>

        {/* Routes */}
        <Routes>
          <Route path="/" element={<UploadPage />} />
          <Route path="/job/:jobId" element={<JobDetailsPage />} />
          <Route path="/dashboard" element={<DashboardPage />} />
        </Routes>

        {/* Footer */}
        <footer className="bg-white border-t border-gray-200 mt-12">
          <div className="max-w-7xl mx-auto px-4 py-6 text-center text-gray-600 text-sm">
            <p>© 2024 Business Automation API. Built with FastAPI + React</p>
          </div>
        </footer>
      </div>
    </Router>
  );
}

export default App;
