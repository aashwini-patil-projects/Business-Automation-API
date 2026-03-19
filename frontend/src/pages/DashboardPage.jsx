import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { listJobs } from '../services/api';
import { 
  CheckCircle, 
  Clock, 
  Loader2, 
  XCircle,
  FileText,
  Upload,
  RefreshCw
} from 'lucide-react';

const DashboardPage = () => {
  const [jobs, setJobs] = useState([]);
  const [total, setTotal] = useState(0);
  const [loading, setLoading] = useState(true);
  const navigate = useNavigate();

  useEffect(() => {
    fetchJobs();
  }, []);

  const fetchJobs = async () => {
    try {
      const data = await listJobs(0, 20);
      setJobs(data.jobs);
      setTotal(data.total);
      setLoading(false);
    } catch (err) {
      console.error('Failed to fetch jobs', err);
      setLoading(false);
    }
  };

  const getStatusIcon = (status) => {
    switch (status) {
      case 'completed':
        return <CheckCircle className="w-5 h-5 text-green-500" />;
      case 'processing':
        return <Loader2 className="w-5 h-5 text-blue-500 animate-spin" />;
      case 'failed':
        return <XCircle className="w-5 h-5 text-red-500" />;
      default:
        return <Clock className="w-5 h-5 text-yellow-500" />;
    }
  };

  const getStatusColor = (status) => {
    switch (status) {
      case 'completed':
        return 'bg-green-100 text-green-800';
      case 'processing':
        return 'bg-blue-100 text-blue-800';
      case 'failed':
        return 'bg-red-100 text-red-800';
      default:
        return 'bg-yellow-100 text-yellow-800';
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 py-12 px-4">
      <div className="max-w-6xl mx-auto">
        {/* Header */}
        <div className="flex items-center justify-between mb-8">
          <div>
            <h1 className="text-3xl font-bold text-gray-800 mb-2">
              Job Dashboard
            </h1>
            <p className="text-gray-600">
              Total Jobs: {total}
            </p>
          </div>
          <div className="flex gap-3">
            <button
              onClick={fetchJobs}
              className="btn-secondary flex items-center"
            >
              <RefreshCw className="w-4 h-4 mr-2" />
              Refresh
            </button>
            <button
              onClick={() => navigate('/')}
              className="btn-primary flex items-center"
            >
              <Upload className="w-4 h-4 mr-2" />
              New Upload
            </button>
          </div>
        </div>

        {/* Jobs List */}
        {loading ? (
          <div className="card text-center py-12">
            <Loader2 className="w-12 h-12 text-blue-600 animate-spin mx-auto mb-4" />
            <p className="text-gray-600">Loading jobs...</p>
          </div>
        ) : jobs.length === 0 ? (
          <div className="card text-center py-12">
            <FileText className="w-16 h-16 text-gray-400 mx-auto mb-4" />
            <h3 className="text-xl font-semibold text-gray-800 mb-2">
              No jobs yet
            </h3>
            <p className="text-gray-600 mb-6">
              Upload your first CSV file to get started
            </p>
            <button
              onClick={() => navigate('/')}
              className="btn-primary inline-flex items-center"
            >
              <Upload className="w-4 h-4 mr-2" />
              Upload CSV
            </button>
          </div>
        ) : (
          <div className="space-y-4">
            {jobs.map((job) => (
              <div
                key={job.id}
                onClick={() => navigate(`/job/${job.id}`)}
                className="card hover:shadow-xl transition-all cursor-pointer"
              >
                <div className="flex items-center justify-between">
                  <div className="flex items-center flex-1">
                    {getStatusIcon(job.status)}
                    <div className="ml-4 flex-1">
                      <h3 className="font-semibold text-gray-800 flex items-center">
                        <FileText className="w-4 h-4 mr-2 text-gray-500" />
                        {job.filename}
                      </h3>
                      <p className="text-sm text-gray-500 mt-1">
                        ID: {job.id}
                      </p>
                    </div>
                  </div>
                  
                  <div className="flex items-center gap-4">
                    <div className="text-right">
                      <p className="text-sm text-gray-600">
                        {new Date(job.created_at).toLocaleDateString()}
                      </p>
                      <p className="text-xs text-gray-500">
                        {new Date(job.created_at).toLocaleTimeString()}
                      </p>
                    </div>
                    <span className={`px-3 py-1 rounded-full text-xs font-semibold ${getStatusColor(job.status)}`}>
                      {job.status}
                    </span>
                  </div>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
};

export default DashboardPage;
