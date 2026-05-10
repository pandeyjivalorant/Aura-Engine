/**
 * SearchBar — Main vibe search input with animated glow
 */
import { useState, useRef } from 'react';

const PLACEHOLDER_EXAMPLES = [
  'mysterious gothic midnight gala look...',
  'cozy autumn bookstore aesthetic...',
  'bold streetwear neon night vibes...',
  'elegant minimalist wedding guest...',
  'retro 70s disco glam outfit...',
];

export default function SearchBar({ onSearch, loading }) {
  const [query, setQuery] = useState('');
  const [placeholderIdx] = useState(() => Math.floor(Math.random() * PLACEHOLDER_EXAMPLES.length));
  const inputRef = useRef(null);

  const handleSubmit = (e) => {
    e.preventDefault();
    if (query.trim().length >= 2 && !loading) {
      onSearch(query);
    }
  };

  return (
    <form className="search-bar" onSubmit={handleSubmit}>
      <div className={`search-input-wrapper ${loading ? 'searching' : ''}`}>
        <div className="search-icon">
          {loading ? (
            <svg className="spinner" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5">
              <circle cx="12" cy="12" r="10" strokeDasharray="31.4" strokeDashoffset="10" />
            </svg>
          ) : (
            <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
              <circle cx="11" cy="11" r="8" />
              <path d="m21 21-4.3-4.3" />
            </svg>
          )}
        </div>
        <input
          ref={inputRef}
          id="vibe-search-input"
          type="text"
          className="search-input"
          placeholder={PLACEHOLDER_EXAMPLES[placeholderIdx]}
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          disabled={loading}
          autoComplete="off"
          spellCheck="false"
        />
        <button
          type="submit"
          className="search-submit"
          disabled={loading || query.trim().length < 2}
          id="search-submit-btn"
        >
          {loading ? 'Searching...' : 'Search Vibe'}
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5">
            <path d="M5 12h14M12 5l7 7-7 7" />
          </svg>
        </button>
      </div>
      <p className="search-hint">
        <span className="hint-icon">✦</span>
        Powered by Llama-3 vibe decomposition + semantic vector search
      </p>
    </form>
  );
}
