package com.cropshift.controller;

import com.cropshift.config.JwtUtil;
import com.cropshift.model.Farmer;
import com.cropshift.repository.FarmerRepository;
import jakarta.validation.Valid;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.web.bind.annotation.*;
import java.util.Map;

@RestController
@RequestMapping("/api/auth")
public class AuthController {

    @Autowired private FarmerRepository farmerRepo;
    @Autowired private PasswordEncoder passwordEncoder;
    @Autowired private JwtUtil jwtUtil;

    @PostMapping("/register")
    public ResponseEntity<?> register(@Valid @RequestBody Farmer farmer) {
        if (farmerRepo.existsByEmail(farmer.getEmail())) {
            return ResponseEntity.badRequest().body(Map.of("error", "Email already registered"));
        }
        farmer.setPassword(passwordEncoder.encode(farmer.getPassword()));
        Farmer saved = farmerRepo.save(farmer);
        String token = jwtUtil.generateToken(saved.getEmail(), saved.getId());
        return ResponseEntity.ok(Map.of(
            "token", token,
            "id", saved.getId(),
            "name", saved.getName(),
            "email", saved.getEmail(),
            "location", saved.getLocation() != null ? saved.getLocation() : ""
        ));
    }

    @PostMapping("/login")
    public ResponseEntity<?> login(@RequestBody Map<String, String> credentials) {
        String email = credentials.get("email");
        String password = credentials.get("password");

        return farmerRepo.findByEmail(email)
            .filter(f -> passwordEncoder.matches(password, f.getPassword()))
            .map(f -> {
                String token = jwtUtil.generateToken(f.getEmail(), f.getId());
                return ResponseEntity.ok(Map.of(
                    "token", token,
                    "id", f.getId(),
                    "name", f.getName(),
                    "email", f.getEmail(),
                    "location", f.getLocation() != null ? f.getLocation() : ""
                ));
            })
            .orElse(ResponseEntity.status(401).body(Map.of("error", "Invalid credentials")));
    }
}
