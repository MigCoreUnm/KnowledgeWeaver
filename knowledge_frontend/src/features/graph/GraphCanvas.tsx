import ReactFlow, { Background, Controls, MiniMap, BackgroundVariant } from 'reactflow';
// Important: Import React Flow styles
import 'reactflow/dist/style.css';

// Mock nodes and edges using our defined color palette
const mockNodes = [
  {
    id: '1',
    position: { x: 100, y: 100 },
    data: { label: 'Project Alpha' },
    // Using Tailwind colors: cyan-500 (Hex approximation for direct styling)
    style: { background: '#06b6d4', color: '#fff', borderColor: '#06b6d4', borderRadius: '8px', padding: '10px', fontWeight: 'bold' }
  },
  {
    id: '2',
    position: { x: 300, y: 100 },
    data: { label: 'Jane Doe' },
    // Using Tailwind colors: purple-500
    style: { background: '#a855f7', color: '#fff', borderColor: '#a855f7', borderRadius: '8px', padding: '10px', fontWeight: 'bold' }
  },
];
const mockEdges = [{ id: 'e1-2', source: '2', target: '1', label: 'MANAGES', animated: true }];

export const GraphCanvas = () => {
  return (
    // The container must have a height and width defined
    <div style={{ width: '100%', height: '100%' }}>
      <ReactFlow
        nodes={mockNodes}
        edges={mockEdges}
        fitView
        // Apply dark theme styles (React Flow respects this if the parent has .dark)
        className="react-flow-dark"
      >
        <Controls />
        <MiniMap />
        {/* Background dots provide depth */}
        <Background variant={BackgroundVariant.Dots} gap={12} size={1} />
      </ReactFlow>
    </div>
  );
};