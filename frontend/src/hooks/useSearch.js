/**
 * useSearch — Hook for GET /api/search?q={query}
 */
import { useState, useCallback } from 'react';

const API_BASE = 'http://localhost:8000';

export function useSearch() {
  const [results, setResults] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const search = useCallback(async (query) => {
    if (!query || query.trim().length < 2) {
      setResults([]);
      return;
    }

    setLoading(true);
    setError(null);

    try {
      const res = await fetch(
        `${API_BASE}/api/search?q=${encodeURIComponent(query.trim())}`
      );

      if (!res.ok) throw new Error(`Search failed (${res.status})`);

      const data = await res.json();
      setResults(data.results || []);
    } catch (err) {
      console.error('Search error:', err);
      setError(err.message);
      setResults([]);
    } finally {
      setLoading(false);
    }
  }, []);

  return { results, loading, error, search };
}

export default useSearch;
