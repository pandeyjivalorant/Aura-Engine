/**
 * AuraSearch — Main App
 * Dark cinematic search UI with live results
 */
import { useState, useEffect, useRef } from 'react';
import { useSearch } from './hooks/useSearch';
import './App.css';

function App() {
  const [query, setQuery] = useState('');
  const { results, loading, error, search } = useSearch();
  const debounceRef = useRef(null);

  // Live search on typing (debounced 400ms)
  useEffect(() => {
    clearTimeout(debounceRef.current);
    if (query.trim().length >= 2) {
      debounceRef.current = setTimeout(() => search(query), 400);
    }
    return () => clearTimeout(debounceRef.current);
  }, [query, search]);

  return (
    <div className="app">
      {/* Ambient glow */}
      <div className="ambient-orb orb-1" aria-hidden="true" />
      <div className="ambient-orb orb-2" aria-hidden="true" />

      {/* Header */}
      <header className="app-header">
        <div className="header-inner">
          <div className="logo">
            <span className="logo-icon">✦</span>
            <div>
              <h1 className="logo-text">AuraSearch</h1>
              <p className="logo-sub">Search by vibe, not keywords</p>
            </div>
          </div>
          <span className="header-badge">
            <span className="dot green" /> Semantic Engine
          </span>
        </div>
      </header>

      {/* Main */}
      <main className="app-main">
        {/* Hero */}
        <section className="hero">
          <h2 className="hero-title">
            Find products that match your <span className="gradient">vibe</span>
          </h2>
          <p className="hero-sub">
            Type a mood, aesthetic, or feeling — AI finds matching products instantly.
          </p>
        </section>

        {/* Search Bar */}
        <div className="search-wrap">
          <div className={`search-box ${loading ? 'glow' : ''}`}>
            <svg className="search-icon" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
              <circle cx="11" cy="11" r="8" />
              <path d="m21 21-4.3-4.3" />
            </svg>
            <input
              id="search-input"
              type="text"
              className="search-input"
              placeholder="Try: dark aesthetic room, retro vintage vibes, cozy autumn..."
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              autoComplete="off"
              spellCheck="false"
            />
            {loading && <span className="spinner" />}
          </div>
          <p className="search-hint">✦ Powered by ChromaDB vector search + Llama-3 enrichment</p>
        </div>

        {/* Error */}
        {error && (
          <div className="error-bar">⚠ {error}</div>
        )}

        {/* Results */}
        {results.length > 0 && (
          <section className="results">
            <p className="results-count">{results.length} results found</p>
            <div className="results-grid">
              {results.map((item, i) => (
                <div key={item.id} className="result-card" style={{ animationDelay: `${i * 60}ms` }}>
                  <div className="card-top">
                    <h3 className="card-title">{item.title}</h3>
                    <span className="card-score">
                      {(1 - item.distance).toFixed(2)}
                    </span>
                  </div>
                  <div className="card-vibes">
                    {item.vibes.split(',').map((v, j) => (
                      <span key={j} className="vibe-pill">{v.trim()}</span>
                    ))}
                  </div>
                  <div className="card-id">ID: {item.id}</div>
                </div>
              ))}
            </div>
          </section>
        )}

        {/* Empty state */}
        {!loading && results.length === 0 && query.length >= 2 && !error && (
          <div className="empty">
            <p>No results for "<strong>{query}</strong>"</p>
          </div>
        )}

        {/* Landing */}
        {query.length < 2 && results.length === 0 && (
          <section className="landing">
            <div className="feature-cards">
              <div className="feature-card">
                <span className="feat-icon">🧠</span>
                <h3>Vibe Enrichment</h3>
                <p>Llama-3 generates aesthetic tags for every product</p>
              </div>
              <div className="feature-card">
                <span className="feat-icon">🔍</span>
                <h3>Semantic Search</h3>
                <p>ChromaDB finds products by meaning, not keywords</p>
              </div>
              <div className="feature-card">
                <span className="feat-icon">⚡</span>
                <h3>Instant Results</h3>
                <p>Results appear as you type — no submit button needed</p>
              </div>
            </div>
            <div className="examples">
              <p className="examples-label">TRY SEARCHING FOR:</p>
              <div className="example-pills">
                {['dark aesthetic room', 'retro vintage', 'pink cute kawaii', 'outdoor adventure', 'minimalist elegant'].map((ex) => (
                  <button key={ex} className="example-pill" onClick={() => setQuery(ex)}>
                    ✦ {ex}
                  </button>
                ))}
              </div>
            </div>
          </section>
        )}
      </main>

      {/* Footer */}
      <footer className="app-footer">
        <span className="footer-accent">✦ AuraSearch</span> — ChromaDB + Llama-3 + FastAPI + React
      </footer>
    </div>
  );
}

export default App;
