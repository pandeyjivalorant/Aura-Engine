/**
 * VibePanel — AI reasoning dashboard showing decomposed vibe from LLM
 */

export default function VibePanel({ decomposedVibe, llmAvailable, totalResults, filteredByGuardrail }) {
  if (!decomposedVibe) return null;

  return (
    <div className="vibe-panel">
      <div className="vibe-panel-header">
        <div className="vibe-panel-title">
          <span className="vibe-icon">🧠</span>
          <h3>AI Vibe Decomposition</h3>
          <span className={`llm-badge ${llmAvailable ? 'online' : 'offline'}`}>
            {llmAvailable ? '✦ Llama-3 Online' : '⚡ Fallback Mode'}
          </span>
        </div>
        <div className="vibe-stats">
          <span className="stat">
            <strong>{totalResults}</strong> results
          </span>
          {filteredByGuardrail > 0 && (
            <span className="stat guardrail">
              <strong>{filteredByGuardrail}</strong> filtered by guardrail
            </span>
          )}
        </div>
      </div>

      <div className="vibe-grid">
        {/* Aesthetic Tags */}
        {decomposedVibe.aesthetic_tags?.length > 0 && (
          <div className="vibe-section">
            <span className="vibe-label">
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                <path d="M12 2L2 7l10 5 10-5-10-5zM2 17l10 5 10-5M2 12l10 5 10-5" />
              </svg>
              Aesthetic
            </span>
            <div className="vibe-tags-list">
              {decomposedVibe.aesthetic_tags.map((tag, i) => (
                <span key={i} className="vibe-tag-pill aesthetic">{tag}</span>
              ))}
            </div>
          </div>
        )}

        {/* Color Palette */}
        {decomposedVibe.color_palette?.length > 0 && (
          <div className="vibe-section">
            <span className="vibe-label">
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                <circle cx="12" cy="12" r="10" />
                <circle cx="12" cy="12" r="3" />
              </svg>
              Colors
            </span>
            <div className="vibe-tags-list">
              {decomposedVibe.color_palette.map((color, i) => (
                <span key={i} className="vibe-tag-pill color">{color}</span>
              ))}
            </div>
          </div>
        )}

        {/* Style Keywords */}
        {decomposedVibe.style_keywords?.length > 0 && (
          <div className="vibe-section">
            <span className="vibe-label">
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                <path d="M4 15s1-1 4-1 5 2 8 2 4-1 4-1V3s-1 1-4 1-5-2-8-2-4 1-4 1z" />
                <line x1="4" y1="22" x2="4" y2="15" />
              </svg>
              Style
            </span>
            <div className="vibe-tags-list">
              {decomposedVibe.style_keywords.map((kw, i) => (
                <span key={i} className="vibe-tag-pill style">{kw}</span>
              ))}
            </div>
          </div>
        )}

        {/* Occasion & Mood */}
        <div className="vibe-section">
          <span className="vibe-label">
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
              <path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z" />
            </svg>
            Mood & Occasion
          </span>
          <div className="vibe-tags-list">
            {decomposedVibe.mood && (
              <span className="vibe-tag-pill mood">{decomposedVibe.mood}</span>
            )}
            {decomposedVibe.occasion && (
              <span className="vibe-tag-pill occasion">{decomposedVibe.occasion}</span>
            )}
          </div>
        </div>

        {/* Refined Search Text */}
        {decomposedVibe.refined_search_text && (
          <div className="vibe-section refined">
            <span className="vibe-label">
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                <polyline points="4 17 10 11 4 5" />
                <line x1="12" y1="19" x2="20" y2="19" />
              </svg>
              Refined Query
            </span>
            <p className="refined-text">"{decomposedVibe.refined_search_text}"</p>
          </div>
        )}
      </div>
    </div>
  );
}
