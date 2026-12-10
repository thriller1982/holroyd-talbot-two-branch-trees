import assert from 'node:assert/strict';

// The low two bits of a face are the leaves. The other bits form an
// independent subset of the connector path.
function makeFaces(pathLength) {
  const faces = [];
  for (let face = 1; face < (1 << (pathLength + 2)); face++) {
    const connector = face >> 2;
    if ((connector & (connector >> 1)) === 0) faces.push(face);
  }
  return faces;
}

function bitCount(bits) {
  let count = 0;
  for (; bits !== 0n; bits &= bits - 1n) count++;
  return count;
}

function forEachMaximalIntersectingFamily(faces, onFamily) {
  const bits = faces.map((_, index) => 1n << BigInt(index));
  const indexOf = new Map(bits.map((bit, index) => [bit, index]));
  const adjacent = faces.map((face, index) => faces.reduce((neighbors, other, j) => {
    return j !== index && (face & other) !== 0 ? neighbors | bits[j] : neighbors;
  }, 0n));
  const chosen = [];

  // Bron–Kerbosch. The two masks represent available and already explored faces
  // that meet every chosen face.
  function visit(available, explored) {
    if (available === 0n) {
      if (explored === 0n) onFamily(chosen);
      return;
    }

    let pivot;
    let bestScore = -1;
    for (let candidates = available | explored; candidates !== 0n; candidates &= candidates - 1n) {
      const index = indexOf.get(candidates & -candidates);
      const score = bitCount(available & adjacent[index]);
      if (score > bestScore) {
        pivot = index;
        bestScore = score;
      }
    }

    for (let branches = available & ~adjacent[pivot]; branches !== 0n; branches &= branches - 1n) {
      const bit = branches & -branches;
      const index = indexOf.get(bit);
      chosen.push(index);
      visit(available & adjacent[index], explored & adjacent[index]);
      chosen.pop();
      available ^= bit;
      explored |= bit;
    }
  }

  visit((1n << BigInt(faces.length)) - 1n, 0n);
}

function maximalIntersectingFamilies(faces) {
  const families = [];
  forEachMaximalIntersectingFamily(faces, family => families.push([...family]));
  return families;
}

function starMultisets(faces, labelCount, copies) {
  const stars = Array.from({ length: labelCount }, (_, label) => {
    return faces.flatMap((face, index) => (face & (1 << label)) !== 0 ? [index] : []);
  });
  const capacity = new Uint8Array(faces.length);
  const multisets = [];

  function visit(first, remaining, total) {
    if (remaining === 0) {
      multisets.push({ capacity: capacity.slice(), total });
      return;
    }
    for (let label = first; label < labelCount; label++) {
      const star = stars[label];
      for (const index of star) capacity[index]++;
      visit(label, remaining - 1, total + star.length);
      for (const index of star) capacity[index]--;
    }
  }

  visit(0, copies, 0);
  return multisets;
}

function hasCertificate(family, subsets, multisets, copies) {
  candidate:
  for (const { capacity, total } of multisets) {
    if (total < copies * family.length) continue;

    const availableTargets = family.map(face => subsets[face].reduce((count, target) => {
      return count + capacity[target];
    }, 0));
    if (availableTargets.some(count => count < copies)) continue;

    const order = family.map((_, index) => index).sort((a, b) => availableTargets[a] - availableTargets[b]);
    const owners = Array.from(capacity, () => []);
    const seen = new Int32Array(capacity.length);
    let search = 0;

    // Capacitated bipartite augmenting path. Owners record the distinct source
    // copies already assigned to the available copies of one target face.
    function assign(source) {
      for (const target of subsets[source]) {
        if (capacity[target] === 0 || seen[target] === search) continue;
        seen[target] = search;
        const assigned = owners[target];
        if (assigned.length < capacity[target]) {
          assigned.push(source);
          return true;
        }
        for (let position = 0; position < assigned.length; position++) {
          if (assign(assigned[position])) {
            assigned[position] = source;
            return true;
          }
        }
      }
      return false;
    }

    for (const index of order) {
      for (let copy = 0; copy < copies; copy++) {
        search++;
        if (!assign(family[index])) continue candidate;
      }
    }
    return true;
  }
  return false;
}

function verifyProfiles(pathLength, expectedFamilies, expectedProfiles, maxCopies) {
  const faces = makeFaces(pathLength);
  const specialLabels = 3 | (1 << 2) | (1 << (pathLength + 1));
  const base = 1 << (pathLength + 2);
  const keys = faces.map(face => bitCount(BigInt(face)) * base + (face & specialLabels));
  const profiles = [...new Set(keys)].sort((a, b) => a - b);
  const indices = new Map(profiles.map((key, index) => [key, index]));
  const profileOf = keys.map(key => indices.get(key));
  const specs = profiles.map(key => ({ size: Math.floor(key / base), flags: key % base }));
  const targets = specs.map(source => specs.flatMap((target, index) => {
    const compatible = target.size <= source.size && (target.flags & ~source.flags) === 0;
    const excludesDroppedRankToSingletonLeaf =
      target.size === 1 && (target.flags & 3) !== 0 && source.size > 1;
    return compatible && !excludesDroppedRankToSingletonLeaf ? [index] : [];
  }));
  const byCopies = Array.from({ length: maxCopies }, (_, index) => {
    const copies = index + 1;
    return starMultisets(faces, pathLength + 2, copies).map(original => {
      const capacity = new Uint16Array(profiles.length);
      original.capacity.forEach((value, index) => {
        capacity[profileOf[index]] += value;
      });
      return { capacity, total: original.total };
    });
  });
  let familyCount = 0;
  const checked = new Set();
  forEachMaximalIntersectingFamily(faces, family => {
    familyCount++;
    const counts = new Uint16Array(profiles.length);
    for (const index of family) counts[profileOf[index]]++;
    const signature = String.fromCharCode(...counts);
    if (checked.has(signature)) return;
    if (!family.some(index => specs[profileOf[index]].size === 1)) {
      const sourceProfiles = family.map(index => profileOf[index]);
      assert.ok(byCopies.some((multisets, index) => hasCertificate(
        sourceProfiles, targets, multisets, index + 1
      )), `No certificate for n=${pathLength}, family=${family.map(index => faces[index]).join(',')}`);
    }
    checked.add(signature);
  });
  assert.equal(familyCount, expectedFamilies);
  assert.equal(checked.size, expectedProfiles);
  console.log(`n=${pathLength}: verified ${familyCount} maximal intersecting families (${checked.size} profiles) with at most ${maxCopies} star copies`);
}

// For each family F, match k copies of every face of F into k full stars,
// allowing a target only if its weight is at least its source's weight in
// the order proved in the checkpoint. The sum of those stars is at least k*w(F).
// A maximal intersecting family suffices because the weights are nonnegative.
for (const [pathLength, copies, expectedFamilies] of [[4, 4, 28], [5, 8, 105], [6, 8, 364], [7, 8, 3724]]) {
  const faces = makeFaces(pathLength);
  const families = maximalIntersectingFamilies(faces);
  assert.equal(families.length, expectedFamilies, `Incorrect maximal family count for n=${pathLength}`);

  const specialLabels = 3 | (1 << 2) | (1 << (pathLength + 1));
  const sizes = faces.map(face => bitCount(BigInt(face)));
  const targets = faces.map((face, source) => faces.flatMap((other, target) => {
    const contained = (face & other) === other;
    const lowerWeightOrder = sizes[target] <= sizes[source] && (other & specialLabels & ~face) === 0;
    return (pathLength === 7 ? lowerWeightOrder : contained) ? [target] : [];
  }));
  const multisets = starMultisets(faces, pathLength + 2, copies);
  for (const family of families) {
    assert.ok(hasCertificate(family, targets, multisets, copies),
      `No certificate for n=${pathLength}, family=${family.map(index => faces[index]).join(',')}`);
  }
  console.log(`n=${pathLength}: verified ${families.length} maximal intersecting families with ${copies} star copies`);
}

verifyProfiles(8, 30324, 23502, 5);
if (process.argv.includes('--n9')) verifyProfiles(9, 1998257, 1016276, 6);
