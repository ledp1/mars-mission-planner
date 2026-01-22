import React, { useRef } from 'react';
import { Canvas } from '@react-three/fiber';
import { OrbitControls, Stars, Text } from '@react-three/drei';
import Earth from './Earth';
import Mars from './Mars';
import Trajectory from './Trajectory';

function Scene3D({ trajectory, earthPosition, marsPosition }) {
  const controlsRef = useRef();

  return (
    <Canvas
      camera={{ position: [0, 0, 5], fov: 50 }}
      style={{ background: '#000011' }}
    >
      <ambientLight intensity={0.5} />
      <pointLight position={[0, 0, 0]} intensity={1} />
      <directionalLight position={[5, 5, 5]} intensity={0.5} />

      <Stars radius={300} depth={50} count={5000} factor={4} />

      {/* Sun at origin */}
      <mesh position={[0, 0, 0]}>
        <sphereGeometry args={[0.1, 32, 32]} />
        <meshBasicMaterial color="#ffaa00" />
      </mesh>

      {/* Earth */}
      {earthPosition && (
        <Earth position={[earthPosition.x, earthPosition.y, earthPosition.z]} />
      )}

      {/* Mars */}
      {marsPosition && (
        <Mars position={[marsPosition.x, marsPosition.y, marsPosition.z]} />
      )}

      {/* Trajectory */}
      {trajectory && <Trajectory points={trajectory} />}

      {/* Labels */}
      {earthPosition && (
        <Text
          position={[earthPosition.x, earthPosition.y + 0.3, earthPosition.z]}
          fontSize={0.15}
          color="#4a9eff"
          anchorX="center"
          anchorY="middle"
        >
          Earth
        </Text>
      )}

      {marsPosition && (
        <Text
          position={[marsPosition.x, marsPosition.y + 0.3, marsPosition.z]}
          fontSize={0.15}
          color="#ff6b6b"
          anchorX="center"
          anchorY="middle"
        >
          Mars
        </Text>
      )}

      <OrbitControls
        ref={controlsRef}
        enablePan={true}
        enableZoom={true}
        enableRotate={true}
        minDistance={2}
        maxDistance={20}
      />
    </Canvas>
  );
}

export default Scene3D;
