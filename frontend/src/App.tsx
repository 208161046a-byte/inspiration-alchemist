import React, { useState } from 'react';
import GraphView from './components/GraphView';
import './App.css';

interface NarrativeGraph {
  graph_id: string;
  core_concept: string;
  nodes: any[];
  edges: any[];
  characters: string[];
  conflicts: string[];
  consistency_score: number;
  status: string;
}

function App() {
  const [coreConcept, setCoreConcept] = useState('');
  const [graph, setGraph] = useState<NarrativeGraph | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleGenerate = async () => {
    if (!coreConcept.trim()) {
      setError('请输入核心意象');
      return;
    }

    setLoading(true);
    setError('');

    try {
      const response = await fetch('http://localhost:8000/api/v1/creation/start', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          core_concept: coreConcept,
        }),
      });

      if (!response.ok) {
        throw new Error('生成失败');
      }

      const data = await response.json();

      // 获取任务结果
      const resultResponse = await fetch(`http://localhost:8000/api/v1/creation/${data.task_id}/status`);
      const resultData = await resultResponse.json();

      if (resultData.result && resultData.result.graph) {
        setGraph(resultData.result.graph);
      }
    } catch (err) {
      setError('生成过程中发生错误,请重试');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="App">
      <header className="app-header">
        <h1>灵感炼金士</h1>
        <p className="subtitle">多Agent创意孵化系统</p>
      </header>

      <main className="app-main">
        <section className="input-section">
          <div className="input-container">
            <label htmlFor="core-concept">输入核心意象:</label>
            <input
              id="core-concept"
              type="text"
              value={coreConcept}
              onChange={(e) => setCoreConcept(e.target.value)}
              placeholder="例如: 废土上的最后一座图书馆"
              onKeyDown={(e) => e.key === 'Enter' && handleGenerate()}
            />
            <button onClick={handleGenerate} disabled={loading}>
              {loading ? '生成中...' : '开始孵化'}
            </button>
          </div>
          {error && <div className="error-message">{error}</div>}
        </section>

        {graph && (
          <section className="graph-section">
            <div className="graph-info">
              <h2>{graph.core_concept}</h2>
              <div className="stats">
                <span>节点数: {graph.nodes.length}</span>
                <span>一致性评分: {(graph.consistency_score * 100).toFixed(1)}%</span>
              </div>
            </div>
            <GraphView graph={graph} />
          </section>
        )}
      </main>
    </div>
  );
}

export default App;
