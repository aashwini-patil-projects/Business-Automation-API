import { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { getJob, downloadReport } from '../services/api';
import { 
  CheckCircle, 
  Clock, 
  Loader2, 
  XCircle, 
  Download, 
  ArrowLeft,
  FileText,
  BarChart3
} from 'lucide-react';

const JobDetailsPage = () => {
  const { jobId } = useParams();
  const navigate = useNavigate();
  const [job, setJob] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchJob();
    const interval = setInterval(() => {
      if (job?.status !== 'completed' && job?.status !== 'failed') {
        fetchJob();
      }
    }, 3000);

    return () => clearInterval(interval);
  }, [jobId]);

  const fetchJob = async () => {
    try {
      const data = await getJob(jobId);
      setJob(data);
      setLoading(false);
    } catch (err) {
      setError('Failed to fetch job details');
      setLoading(false);
    }
  };

  const getStatusIcon = (status) => {
    switch (status) {
      case 'completed':
        return <CheckCircle className="w-12 h-12 text-green-500" />;
      case 'processing':
        return <Loader2 className="w-12 h-12 text-blue-500 animate-spin" />;
      case 'failed':
        return <XCircle className="w-12 h-12 text-red-500" />;
      default:
        return <Clock className="w-12 h-12 text-yellow-500" />;
    }
  };

  const getStatusColor = (status) => {
    switch (status) {
      case 'completed':
        return 'bg-green-100 text-green-800 border-green-200';
      case 'processing':
        return 'bg-blue-100 text-blue-800 border-blue-200';
      case 'failed':
        return 'bg-red-100 text-red-800 border-red-200';
      default:
        return 'bg-yellow-100 text-yellow-800 border-yellow-200';
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 flex items-center justify-center">
        <Loader2 className="w-12 h-12 text-blue-600 animate-spin" />
      </div>
    );
  }

  if (error) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 flex items-center justify-center">
        <div className="card max-w-md text-center">
          <XCircle className="w-16 h-16 text-red-500 mx-auto mb-4" />
          <h2 className="text-xl font-bold text-gray-800 mb-2">Error</h2>
          <p className="text-gray-600">{error}</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 py-12 px-4">
      <div className="max-w-4xl mx-auto">
        {/* Back Button */}
        <button
          onClick={() => navigate('/')}
          className="flex items-center text-gray-600 hover:text-gray-800 mb-6 transition-colors"
        >
          <ArrowLeft className="w-5 h-5 mr-2" />
          Back to Upload
        </button>

        {/* Status Card */}
        <div className="card mb-6">
          <div className="flex items-center justify-between mb-6">
            <div className="flex items-center">
              {getStatusIcon(job.status)}
              <div className="ml-4">
                <h1 className="text-2xl font-bold text-gray-800">
                  Job Status
                </h1>
                <p className="text-gray-600 text-sm">ID: {job.id}</p>
              </div>
            </div>
            <span className={`px-4 py-2 rounded-full text-sm font-semibold border ${getStatusColor(job.status)}`}>
              {job.status.toUpperCase()}
            </span>
          </div>

          {/* Job Details */}
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mb-6">
            <div className="bg-gray-50 p-4 rounded-lg">
              <p className="text-sm text-gray-600 mb-1">Filename</p>
              <p className="font-semibold text-gray-800 flex items-center">
                <FileText className="w-4 h-4 mr-2" />
                {job.filename}
              </p>
            </div>
            <div className="bg-gray-50 p-4 rounded-lg">
              <p className="text-sm text-gray-600 mb-1">Created At</p>
              <p className="font-semibold text-gray-800">
                {new Date(job.created_at).toLocaleString()}
              </p>
            </div>
            <div className="bg-gray-50 p-4 rounded-lg">
              <p className="text-sm text-gray-600 mb-1">Updated At</p>
              <p className="font-semibold text-gray-800">
                {new Date(job.updated_at).toLocaleString()}
              </p>
            </div>
            {job.report_path && (
              <div className="bg-gray-50 p-4 rounded-lg">
                <p className="text-sm text-gray-600 mb-1">Report</p>
                <p className="font-semibold text-green-600 flex items-center">
                  <BarChart3 className="w-4 h-4 mr-2" />
                  Ready
                </p>
              </div>
            )}
          </div>

          {/* Download Button */}
          {job.status === 'completed' && job.report_download_link && (
            <a
              href={downloadReport(job.id, job.report_download_link.split('/').pop())}
              download
              className="btn-primary w-full flex items-center justify-center"
            >
              <Download className="w-5 h-5 mr-2" />
              Download Excel Report
            </a>
          )}

          {/* Processing Message */}
          {job.status === 'processing' && (
            <div className="bg-blue-50 border border-blue-200 rounded-lg p-4 text-center">
              <Loader2 className="w-6 h-6 text-blue-600 animate-spin mx-auto mb-2" />
              <p className="text-blue-800 font-medium">
                Processing your CSV file...
              </p>
              <p className="text-blue-600 text-sm mt-1">
                This page will auto-refresh when complete
              </p>
            </div>
          )}

          {/* Pending Message */}
          {job.status === 'pending' && (
            <div className="bg-yellow-50 border border-yellow-200 rounded-lg p-4 text-center">
              <Clock className="w-6 h-6 text-yellow-600 mx-auto mb-2" />
              <p className="text-yellow-800 font-medium">
                Job queued for processing
              </p>
              <p className="text-yellow-600 text-sm mt-1">
                Processing will start shortly
              </p>
            </div>
          )}

          {/* Failed Message */}
          {job.status === 'failed' && (
            <div className="bg-red-50 border border-red-200 rounded-lg p-4 text-center">
              <XCircle className="w-6 h-6 text-red-600 mx-auto mb-2" />
              <p className="text-red-800 font-medium">
                Processing failed
              </p>
              <p className="text-red-600 text-sm mt-1">
                Please try uploading again
              </p>
            </div>
          )}
        </div>

        {/* Info Card */}
        <div className="card">
          <h3 className="text-lg font-semibold text-gray-800 mb-4">
            What happens during processing?
          </h3>
          <div className="space-y-3">
            <div className="flex items-start">
              <div className="w-8 h-8 bg-blue-100 rounded-full flex items-center justify-center mr-3 flex-shrink-0">
                <span className="text-blue-600 font-bold text-sm">1</span>
              </div>
              <div>
                <p className="font-medium text-gray-800">Data Cleaning</p>
                <p className="text-sm text-gray-600">Remove empty rows and duplicates</p>
              </div>
            </div>
            <div className="flex items-start">
              <div className="w-8 h-8 bg-blue-100 rounded-full flex items-center justify-center mr-3 flex-shrink-0">
                <span className="text-blue-600 font-bold text-sm">2</span>
              </div>
              <div>
                <p className="font-medium text-gray-800">Analytics Generation</p>
                <p className="text-sm text-gray-600">Calculate statistics and insights</p>
              </div>
            </div>
            <div className="flex items-start">
              <div className="w-8 h-8 bg-blue-100 rounded-full flex items-center justify-center mr-3 flex-shrink-0">
                <span className="text-blue-600 font-bold text-sm">3</span>
              </div>
              <div>
                <p className="font-medium text-gray-800">Report Creation</p>
                <p className="text-sm text-gray-600">Generate comprehensive Excel report</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default JobDetailsPage;
