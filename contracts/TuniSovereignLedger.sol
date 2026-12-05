// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

/// @title TuniSovereignLedger - Track 06 (TuniSkill-DID) W3C Verifiable Credential ZK Registry
contract TuniSovereignLedger {
    struct VerifiedCredentialAnchor {
        bytes32 zkCommitmentHash;
        string university;
        string agentThreadId;
        uint256 verifiedScoreBasisPoints;
        uint256 maxAllowedBasisPoints;
        uint256 timestamp;
        address verifierAgent;
    }

    mapping(bytes32 => VerifiedCredentialAnchor) public credentials;
    bytes32[] public credentialHashes;

    event CredentialAnchored(
        bytes32 indexed zkCommitmentHash,
        string university,
        string agentThreadId,
        uint256 verifiedScoreBasisPoints,
        uint256 timestamp
    );

    function anchorZKSettlement(
        bytes32 _zkCommitmentHash,
        string calldata _university,
        string calldata _agentThreadId,
        uint256 _verifiedScoreBasisPoints,
        uint256 _maxAllowedBasisPoints
    ) external {
        require(_verifiedScoreBasisPoints <= _maxAllowedBasisPoints, "Score cap breach rejected by smart contract");
        require(credentials[_zkCommitmentHash].timestamp == 0, "Commitment already anchored");

        credentials[_zkCommitmentHash] = VerifiedCredentialAnchor({
            zkCommitmentHash: _zkCommitmentHash,
            university: _university,
            agentThreadId: _agentThreadId,
            verifiedScoreBasisPoints: _verifiedScoreBasisPoints,
            maxAllowedBasisPoints: _maxAllowedBasisPoints,
            timestamp: block.timestamp,
            verifierAgent: msg.sender
        });
        credentialHashes.push(_zkCommitmentHash);
        emit CredentialAnchored(_zkCommitmentHash, _university, _agentThreadId, _verifiedScoreBasisPoints, block.timestamp);
    }
}
