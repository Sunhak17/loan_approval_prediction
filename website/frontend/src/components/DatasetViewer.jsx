import React, { useState, useEffect, useCallback } from 'react';
import { apiService } from '../services/api';
import '../styles/DatasetViewer.css';

function DatasetViewer() {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [page, setPage] = useState(1);
  const [pageSize, setPageSize] = useState(20);

  const loadDataset = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const response = await apiService.getDataset(page, pageSize);
      setData(response.data.data);
    } catch (err) {
      setError('Failed to load dataset: ' + err.message);
    } finally {
      setLoading(false);
    }
  }, [page, pageSize]);

  useEffect(() => {
    loadDataset();
  }, [loadDataset]);

  const handlePreviousPage = () => {
    if (page > 1) setPage(page - 1);
  };

  const handleNextPage = () => {
    if (data && page < data.pages) setPage(page + 1);
  };

  const handlePageSizeChange = (e) => {
    setPageSize(parseInt(e.target.value));
    setPage(1);
  };

  if (loading) return <div className="dataset-loader">Loading dataset...</div>;
  if (error) return <div className="dataset-error">⚠️ {error}</div>;
  if (!data) return <div className="dataset-error">No data available</div>;

  const columns = data.columns || [];
  const records = data.records || [];

  return (
    <div className="dataset-viewer">
      <div className="dataset-header">
        <h2>📊 Loan Dataset</h2>
        <div className="dataset-stats">
          <span>Total Records: <strong>{data.total}</strong></span>
          <span>| Page: <strong>{page}/{data.pages}</strong></span>
        </div>
      </div>

      {/* Page Size Selector */}
      <div className="controls">
        <label htmlFor="page-size">Rows per page:</label>
        <select id="page-size" value={pageSize} onChange={handlePageSizeChange}>
          <option value="10">10</option>
          <option value="20">20</option>
          <option value="50">50</option>
          <option value="100">100</option>
        </select>
      </div>

      {/* Table */}
      <div className="table-wrapper">
        <table className="dataset-table">
          <thead>
            <tr>
              {columns.map((col) => (
                <th key={col}>{col}</th>
              ))}
            </tr>
          </thead>
          <tbody>
            {records.map((record, idx) => (
              <tr key={idx} className={idx % 2 === 0 ? 'even' : 'odd'}>
                {columns.map((col) => {
                  let value = record[col];
                  
                  // Format values
                  if (value === null || value === undefined) {
                    return <td key={col} className="null-value">N/A</td>;
                  }
                  
                  if (typeof value === 'number') {
                    if (col.includes('Income') || col.includes('Loan')) {
                      return <td key={col} className="number-value">${Number(value).toLocaleString()}</td>;
                    }
                    return <td key={col} className="number-value">{Number(value).toFixed(2)}</td>;
                  }
                  
                  if (col === 'Loan_Status') {
                    const statusClass = value === 'Approved' ? 'status-approved' : 'status-rejected';
                    return <td key={col} className={`status-cell ${statusClass}`}>{value}</td>;
                  }
                  
                  return <td key={col}>{String(value)}</td>;
                })}
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      {/* Pagination Controls */}
      <div className="pagination">
        <button 
          onClick={handlePreviousPage} 
          disabled={page === 1}
          className="pagination-btn"
        >
          ← Previous
        </button>
        <span className="page-info">
          Page {page} of {data.pages}
        </span>
        <button 
          onClick={handleNextPage} 
          disabled={page >= data.pages}
          className="pagination-btn"
        >
          Next →
        </button>
      </div>

      <div className="dataset-footer">
        <p>Showing {records.length} records on this page</p>
      </div>
    </div>
  );
}

export default DatasetViewer;
