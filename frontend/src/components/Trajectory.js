import React, { useMemo } from 'react';
import * as THREE from 'three';

function Trajectory({ points }) {
  const curve = useMemo(() => {
    if (!points || points.length === 0) return null;

    const curvePoints = points.map(p => new THREE.Vector3(p.x, p.y, p.z));
    return new THREE.CatmullRomCurve3(curvePoints, false, 'centripetal');
  }, [points]);

  if (!curve) return null;

  const pointsOnCurve = curve.getPoints(200);
  const geometry = new THREE.BufferGeometry().setFromPoints(pointsOnCurve);

  return (
    <>
      <line geometry={geometry}>
        <lineBasicMaterial color="#00d4ff" linewidth={2} />
      </line>
      
      {/* Add glowing effect with additional line */}
      <line geometry={geometry}>
        <lineBasicMaterial 
          color="#00d4ff" 
          opacity={0.3} 
          transparent 
          linewidth={4}
        />
      </line>

      {/* Spacecraft position (animated along trajectory) */}
      <mesh position={pointsOnCurve[Math.floor(pointsOnCurve.length * 0.3)]}>
        <sphereGeometry args={[0.03, 16, 16]} />
        <meshBasicMaterial color="#ffffff" />
      </mesh>
    </>
  );
}

export default Trajectory;
