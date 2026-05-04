import React, { useEffect, useRef } from 'react';
import * as d3 from 'd3';

interface GraphViewProps {
  graph: {
    nodes: any[];
    edges: any[];
  };
}

const GraphView: React.FC<GraphViewProps> = ({ graph }) => {
  const svgRef = useRef<SVGSVGElement>(null);

  useEffect(() => {
    if (!svgRef.current || !graph.nodes.length) return;

    // 清除之前的内容
    d3.select(svgRef.current).selectAll('*').remove();

    const width = svgRef.current.clientWidth;
    const height = 600;

    // 创建SVG
    const svg = d3.select(svgRef.current)
      .attr('width', width)
      .attr('height', height);

    // 颜色映射
    const colorMap: Record<string, string> = {
      world_state: '#4CAF50',
      character: '#2196F3',
      conflict: '#F44336',
      event: '#FF9800',
      decision: '#9C27B0'
    };

    // 节点大小映射
    const sizeMap: Record<string, number> = {
      world_state: 40,
      character: 30,
      conflict: 25,
      event: 20,
      decision: 20
    };

    // 准备数据
    const nodes = graph.nodes.map(node => ({
      id: node.id,
      type: node.type,
      title: node.title,
      intensity: node.metadata?.intensity || 0
    }));

    const links = graph.edges.map(edge => ({
      source: edge.source,
      target: edge.target,
      weight: edge.weight,
      relationship: edge.relationship
    }));

    // 创建力导向模拟
    const simulation = d3.forceSimulation(nodes)
      .force('link', d3.forceLink(links).id((d: any) => d.id).distance(150))
      .force('charge', d3.forceManyBody().strength(-500))
      .force('center', d3.forceCenter(width / 2, height / 2))
      .force('collision', d3.forceCollide().radius(50));

    // 绘制边
    const link = svg.append('g')
      .attr('class', 'links')
      .selectAll('line')
      .data(links)
      .enter()
      .append('line')
      .attr('stroke', '#999')
      .attr('stroke-opacity', 0.6)
      .attr('stroke-width', (d: any) => Math.sqrt(d.weight) * 3);

    // 绘制节点
    const node = svg.append('g')
      .attr('class', 'nodes')
      .selectAll('circle')
      .data(nodes)
      .enter()
      .append('circle')
      .attr('r', (d: any) => sizeMap[d.type] || 20)
      .attr('fill', (d: any) => {
        // 冲突节点根据强度调整颜色
        if (d.type === 'conflict') {
          const intensity = d.intensity;
          if (intensity >= 8) return '#F44336';
          if (intensity >= 6) return '#FF9800';
          return '#FFEB3B';
        }
        return colorMap[d.type] || '#999';
      })
      .attr('stroke', '#fff')
      .attr('stroke-width', 2)
      .call(drag(simulation));

    // 添加标签
    const label = svg.append('g')
      .attr('class', 'labels')
      .selectAll('text')
      .data(nodes)
      .enter()
      .append('text')
      .text((d: any) => d.title.substring(0, 10))
      .attr('font-size', '12px')
      .attr('text-anchor', 'middle')
      .attr('dy', (d: any) => sizeMap[d.type] + 15)
      .attr('fill', '#333');

    // 添加工具提示
    const tooltip = svg.append('g')
      .attr('class', 'tooltip')
      .style('opacity', 0);

    tooltip.append('rect')
      .attr('width', 200)
      .attr('height', 60)
      .attr('fill', 'rgba(0, 0, 0, 0.8)')
      .attr('rx', 6);

    const tooltipText = tooltip.append('text')
      .attr('x', 10)
      .attr('y', 20)
      .attr('fill', 'white')
      .attr('font-size', '12px');

    // 节点交互
    node.on('mouseover', (event: any, d: any) => {
      tooltip
        .style('opacity', 1)
        .attr('transform', `translate(${event.pageX - width/2 + 20},${event.pageY - height/2 - 40})`);

      tooltipText.html(`
        <tspan x="10" dy="0">${d.title}</tspan>
        <tspan x="10" dy="15">类型: ${d.type}</tspan>
        ${d.intensity ? `<tspan x="10" dy="15">强度: ${d.intensity}</tspan>` : ''}
      `);
    })
    .on('mouseout', () => {
      tooltip.style('opacity', 0);
    });

    // 更新位置
    simulation.on('tick', () => {
      link
        .attr('x1', (d: any) => d.source.x)
        .attr('y1', (d: any) => d.source.y)
        .attr('x2', (d: any) => d.target.x)
        .attr('y2', (d: any) => d.target.y);

      node
        .attr('cx', (d: any) => d.x)
        .attr('cy', (d: any) => d.y);

      label
        .attr('x', (d: any) => d.x)
        .attr('y', (d: any) => d.y);
    });

    // 清理函数
    return () => {
      simulation.stop();
    };
  }, [graph]);

  // 拖拽行为
  function drag(simulation: any) {
    function dragstarted(event: any) {
      if (!event.active) simulation.alphaTarget(0.3).restart();
      event.subject.fx = event.subject.x;
      event.subject.fy = event.subject.y;
    }

    function dragged(event: any) {
      event.subject.fx = event.x;
      event.subject.fy = event.y;
    }

    function dragended(event: any) {
      if (!event.active) simulation.alphaTarget(0);
      event.subject.fx = null;
      event.subject.fy = null;
    }

    return d3.drag()
      .on('start', dragstarted)
      .on('drag', dragged)
      .on('end', dragended);
  }

  return (
    <div className="graph-view">
      <svg ref={svgRef}></svg>
      <div className="legend">
        <div className="legend-item">
          <span className="color-box" style={{ backgroundColor: '#4CAF50' }}></span>
          <span>世界状态</span>
        </div>
        <div className="legend-item">
          <span className="color-box" style={{ backgroundColor: '#2196F3' }}></span>
          <span>角色</span>
        </div>
        <div className="legend-item">
          <span className="color-box" style={{ backgroundColor: '#F44336' }}></span>
          <span>高冲突</span>
        </div>
        <div className="legend-item">
          <span className="color-box" style={{ backgroundColor: '#FF9800' }}></span>
          <span>中冲突</span>
        </div>
        <div className="legend-item">
          <span className="color-box" style={{ backgroundColor: '#FFEB3B' }}></span>
          <span>低冲突</span>
        </div>
      </div>
    </div>
  );
};

export default GraphView;
