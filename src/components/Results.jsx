import React from 'react';
import './Results.css';

const Results = ({ results, onReset }) => {
  // Ensure arrays exist to prevent .map() crash
  const topRoles = results.top_roles || [];
  console.log(results)
  const topIndustries = results.top_industries || [];
  const detailedMatches = results.detailed_matches || [];

  const renderTopRoles = () => (
    <div className="top-section">
      <div className="section-header">
        <h3>Top Recommended Roles</h3>
        <p>Based on your resume, these roles best match your skills</p>
      </div>

      <div className="role-list">
        {topRoles.map((roleData, index) => (
          <div className="role-item" key={index}>
            <div className="role-rank">{index + 1}</div>
            <div className="role-info">
              <h4>{roleData.role}</h4>
              <p>Appeared in {roleData.count} of your top matches</p>
            </div>
            <div className="role-bar">
              <div
                className="bar-fill"
                style={{ width: `${(roleData.count / 300) * 100}%` }}
              ></div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );

  const renderTopIndustries = () => (
    <div className="top-section">
      <div className="section-header">
        <h3>Top Recommended Industries</h3>
        <p>Industries where your skills are most in demand</p>
      </div>

      <div className="industry-list">
        {topIndustries.map((industryData, index) => (
          <div className="industry-item" key={index}>
            <div className="industry-rank">{index + 1}</div>
            <div className="industry-info">
              <h4>{industryData.industry}</h4>
              <p>Appeared in {industryData.count} of your top matches</p>
            </div>
            <div className="industry-bar">
              <div
                className="bar-fill"
                style={{ width: `${(industryData.count / 300) * 100}%` }}
              ></div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );

  const renderJobMatches = () => (
    <div className="detailed-section">
      <div className="section-header">
        <h3>Detailed Job Matches</h3>
        <p>These specific positions best match your profile</p>
      </div>

      <div className="job-matches">
        {detailedMatches.map((match, index) => (
          <div className="job-card" key={index}>
            <div className="job-header">
              <div className="match-percentage">
                <div className="percentage-circle">
                  <span>{match.match_percent}%</span>
                </div>
                <div className="match-label">Match</div>
              </div>

              <div className="job-title">
                <h3>{match.job_title}</h3>
                <div className="company-info">
                  <h4>{match.company}</h4>
                  <p>{match.location} | {match.industry}</p>
                </div>
              </div>
            </div>

            <div className="job-details">
              <div className="details-section">
                <h4>Required Skills</h4>
                <div className="skills-container">
                  {(match.skills || []).map((skill, idx) => (
                    <span key={idx} className="skill-badge">{skill}</span>
                  ))}
                </div>
              </div>

              <div className="details-section">
                <h4>Job Description</h4>
                <div className="job-description">
                  {match.job_description}
                </div>
              </div>

              {match.website && (
                <div className="details-section">
                  <h4>Company Website</h4>
                  <a
                    href={match.website.startsWith('http') ? match.website : `https://${match.website}`}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="website-link"
                  >
                    {match.website}
                  </a>
                </div>
              )}
            </div>
          </div>
        ))}
      </div>
    </div>
  );

  return (
    <section className="results-section">
      <div className="section-header">
        <h2>Your Career Analysis Results</h2>
        <p>Based on our analysis of your resume, here are the best career matches for you</p>
      </div>

      <div className="results-layout">
        <div className="summary-section">
          {renderTopRoles()}
          {renderTopIndustries()}
        </div>

        <div className="details-section">
          {renderJobMatches()}
        </div>
      </div>

      <div className="reset-container">
        <button className="reset-button" onClick={onReset}>
          Analyze Another Resume
        </button>
      </div>
    </section>
  );
};

export default Results;
